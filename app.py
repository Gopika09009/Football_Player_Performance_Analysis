"""FootMetrics local Flask application. Run: python app.py"""
from pathlib import Path
from threading import RLock
from io import BytesIO
import pandas as pd
import plotly
from flask import Flask, render_template, request, jsonify, send_file
from analytics import load_data, options, filtered, summary, player_totals, records

ROOT=Path(__file__).resolve().parent
DATA=ROOT/'data'/'football_real_raw_dataset.csv'
app=Flask(__name__)
app.config['MAX_CONTENT_LENGTH']=35*1024*1024
lock=RLock()
state={'df':load_data(DATA),'name':DATA.name}

def snapshot():
    with lock: return state['df'],state['name']

@app.get('/')
def index(): return render_template('index.html')

@app.get('/vendor/plotly.js')
def plotly_js():
    return send_file(Path(plotly.__file__).parent/'package_data'/'plotly.min.js',mimetype='application/javascript')

@app.get('/api/options')
def api_options():
    df,name=snapshot()
    return jsonify({**options(df),'filename':name,'records':len(df),'columns':len(df.columns)})

@app.get('/api/summary')
def api_summary():
    df,_=snapshot()
    return jsonify(summary(filtered(df,request.args)))

@app.get('/api/compare')
def compare():
    df,_=snapshot(); data=filtered(df, {k:v for k,v in request.args.items() if k!='player'})
    ids=[request.args.get('a',''),request.args.get('b','')]
    data=data[data.id.isin(ids)]
    totals=player_totals(data)
    seasons=data.groupby(['id','season'],as_index=False).agg(goals=('goals','sum'),assists=('assists','sum'))
    return jsonify({'players':records(totals.round(3)),'seasons':records(seasons)})

@app.get('/api/table')
def table():
    df,_=snapshot(); data=filtered(df,request.args)
    q=request.args.get('q','').strip()
    if q:
        data=data[data.player_name.str.contains(q,case=False,regex=False)|data.team_title.str.contains(q,case=False,regex=False)]
    cols=['player_name','team_title','league','season','primary_position','games','time','goals','assists','shots','xg','xa']
    sort=request.args.get('sort','goals'); sort=sort if sort in cols else 'goals'
    data=data.sort_values(sort,ascending=request.args.get('direction')=='asc',kind='stable')
    page=max(1,request.args.get('page',1,type=int)); size=25
    return jsonify({'columns':cols,'rows':records(data[cols].iloc[(page-1)*size:page*size].round(2)),'total':len(data),'page':page,'page_size':size})

@app.get('/api/download')
def download():
    df,_=snapshot(); data=filtered(df,request.args)
    q=request.args.get('q','').strip()
    if q: data=data[data.player_name.str.contains(q,case=False,regex=False)|data.team_title.str.contains(q,case=False,regex=False)]
    if request.args.get('kind')=='players': data=player_totals(data)
    return send_file(BytesIO(data.to_csv(index=False).encode('utf-8-sig')),mimetype='text/csv',as_attachment=True,download_name='footmetrics_export.csv')

@app.post('/api/upload')
def upload():
    file=request.files.get('file')
    if not file or not file.filename.lower().endswith('.csv'): return jsonify(error='Select a CSV file.'),400
    try: df=load_data(file.stream)
    except (ValueError,UnicodeError,pd.errors.ParserError,pd.errors.EmptyDataError) as e: return jsonify(error=str(e)),400
    with lock: state.update(df=df,name=Path(file.filename).name)
    return jsonify(ok=True,records=len(df))

@app.post('/api/reset')
def reset():
    df=load_data(DATA)
    with lock: state.update(df=df,name=DATA.name)
    return jsonify(ok=True)

@app.errorhandler(413)
def too_large(_): return jsonify(error='CSV exceeds the 35 MB upload limit.'),413

if __name__=='__main__': app.run(host='127.0.0.1',port=5000,debug=False)
