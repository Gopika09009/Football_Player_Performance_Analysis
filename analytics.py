"""Data validation and pure analytics functions for FootMetrics."""
from __future__ import annotations
import pandas as pd
import numpy as np

METRICS = ['goals','assists','games','time','shots','key_passes','xg','xa','yellow_cards','red_cards']
REQUIRED = ['id','player_name','team_title','league','season','primary_position', *METRICS]
LEAGUES = {'EPL':'Premier League','La_Liga':'La Liga','Bundesliga':'Bundesliga','Serie_A':'Serie A','Ligue_1':'Ligue 1','RFPL':'Russian Premier League'}
POSITIONS = {'F':'Forward','M':'Midfielder','D':'Defender','GK':'Goalkeeper','S':'Substitute category'}

def load_data(source):
    df = pd.read_csv(source, encoding='utf-8-sig')
    df.columns = df.columns.str.strip().str.lower().str.replace(' ', '_')
    if df.columns.duplicated().any():
        raise ValueError('CSV contains duplicate column names after standardization.')
    missing = set(REQUIRED) - set(df.columns)
    if missing:
        raise ValueError('Missing required columns: ' + ', '.join(sorted(missing)))
    if df.empty:
        raise ValueError('The CSV contains no records.')
    if len(df) > 250_000:
        raise ValueError('Use a CSV with at most 250,000 rows.')
    df = df.drop_duplicates().copy()
    for c in ['id','player_name','team_title','league','season','primary_position']:
        df[c] = df[c].astype('string').str.strip()
        if df[c].isna().any() or df[c].eq('').any():
            raise ValueError(f'Blank values found in {c}. Please correct the source CSV.')
    for c in METRICS:
        df[c] = pd.to_numeric(df[c], errors='coerce')
        if df[c].isna().any() or not np.isfinite(df[c]).all() or (df[c] < 0).any():
            raise ValueError(f'Invalid numeric values in {c}. Please correct the source CSV.')
    df['league'] = df['league'].replace(LEAGUES)
    df['primary_position'] = df['primary_position'].replace(POSITIONS)
    return df

def options(df):
    players = df[['id','player_name']].drop_duplicates('id').sort_values('player_name')
    return {**{c:sorted(df[c].unique().tolist()) for c in ['league','season','team_title','primary_position']}, 'players':players.to_dict('records')}

def filtered(df, args):
    result = df
    for c in ['league','season','team_title','primary_position']:
        if args.get(c):
            result = result[result[c] == args[c]]
    if args.get('player'):
        result = result[result['id'] == str(args['player'])]
    return result

def records(frame):
    # JSON-safe null values, including nullable pandas strings.
    return frame.astype(object).where(pd.notna(frame), None).to_dict('records')

def player_totals(df):
    p = df.groupby('id', as_index=False).agg(player_name=('player_name','first'), **{m:(m,'sum') for m in METRICS})
    p['contributions'] = p.goals + p.assists
    p['goals_per90'] = p.goals.div(p.time.replace(0,np.nan))*90
    p['assists_per90'] = p.assists.div(p.time.replace(0,np.nan))*90
    p['conversion'] = p.goals.div(p.shots.replace(0,np.nan))*100
    p['xg_difference'] = p.goals - p.xg
    p['xa_difference'] = p.assists - p.xa
    return p

def summary(df):
    p=player_totals(df)
    kpis={'records':len(df),'players':df.id.nunique(),'goals':int(df.goals.sum()),'assists':int(df.assists.sum()),'shots':int(df.shots.sum()),'minutes':int(df.time.sum()),'leagues':df.league.nunique(),'seasons':df.season.nunique()}
    kpis={k:int(v) for k,v in kpis.items()}
    top={m:records(p.sort_values([m,'player_name'],ascending=[False,True]).head(10)[['id','player_name',m]].round(3)) for m in ['goals','assists','contributions','shots']}
    leagues=df.groupby('league',as_index=False).agg(goals=('goals','sum'),assists=('assists','sum'),records=('id','size'),players=('id','nunique'),minutes=('time','sum'))
    leagues['goals_per90']=leagues.goals.div(leagues.minutes.replace(0,np.nan))*90
    leagues=leagues.sort_values('goals',ascending=False)
    seasons=df.groupby('season',as_index=False).agg(goals=('goals','sum'),assists=('assists','sum'),xg=('xg','sum'),players=('id','nunique')).sort_values('season')
    positions=df.groupby('primary_position',as_index=False).agg(goals=('goals','sum'),avg_goals=('goals','mean'),records=('id','size')).sort_values('avg_goals',ascending=False)
    corr=df[METRICS].corr().round(3)
    # A deterministic, bounded scatter sample for responsiveness; full data used for all aggregates.
    scatter=df[['player_name','xg','goals','season','league']]
    if len(scatter)>3500: scatter=scatter.sample(3500,random_state=42)
    hist,edges=np.histogram(df.time.to_numpy(),bins=25,range=(0,max(1,int(df.time.max())) if len(df) else 1))
    histogram=[{'label':f'{edges[i]:.0f}–{edges[i+1]:.0f}','count':int(n)} for i,n in enumerate(hist)]
    insights=[]
    if len(p):
        a=top['goals'][0]; b=top['assists'][0]
        insights=[f"{a['player_name']} leads the selected records with {a['goals']:,} goals.", f"{b['player_name']} leads assists with {b['assists']:,}.",f"{leagues.iloc[0].league} has the highest recorded goal total ({int(leagues.iloc[0].goals):,}).", f"The average recorded playing time is {df.time.mean():,.0f} minutes per observation."]
    return {'kpis':kpis,'top':top,'leagues':records(leagues.round(3)),'seasons':records(seasons.round(3)),'positions':records(positions.round(3)),'scatter':records(scatter.round(3)),'scatter_total':len(df),'histogram':histogram,'correlation':{'labels':METRICS,'values':[[None if pd.isna(v) else float(v) for v in row] for row in corr.to_numpy()]},'insights':insights}
