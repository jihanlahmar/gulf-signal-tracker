```python 
"""🇲🇦→🇸🇦 Gulf Signal Tracker | Morocco-Gulf Investment Risk Analytics"""
from dotenv import load_dotenv
import yfinance as yf, requests, pandas as pd, os
from datetime import datetime
from pathlib import Path

load_dotenv()

class GulfSignalTracker:
    def __init__(self):
        self.output_dir = Path("output"); self.output_dir.mkdir(exist_ok=True)
        self.newsapi_key = os.getenv('NEWSAPI_KEY')
        self.exchangerate_key = os.getenv('EXCHANGE_RATE_API_KEY')
    
    def get_gulf_stock_price(self, ticker, name):
        try:
            stock = yf.Ticker(ticker); hist = stock.history(period="7d")
            if hist.empty: return None, None, None
            cur, old = hist['Close'].iloc[-1], hist['Close'].iloc[0]
            chg = ((cur - old) / old) * 100
            return round(cur,2), round(chg,2), "Positive" if chg>0 else "Negative"
        except: return None, None, None
    
    def get_fx_rate(self, base, quote):
        try:
            url = f"https://v6.exchangerate-api.com/v6/{self.exchangerate_key}/pair/{base}/{quote}"
            r = requests.get(url, timeout=5); d = r.json()
            if d['result']=='success': return round(d['conversion_rate'],4), 0.0, "Neutral"
            return None, None, None
        except: return None, None, None
    
    def generate_signal(self, chg, sent):
        if chg is None: return "NEUTRAL", "Insufficient data"
        if chg>1.0 and sent=="Positive": return "BULLISH", f"Price up {chg}%"
        if chg<-1.0 and sent=="Negative": return "BEARISH", f"Price down {chg}%"
        return "NEUTRAL", f"Low volatility ({chg}%)"
    
    def run(self):
        print(f"\n🇲🇦→🇸🇦 Gulf Signal Tracker | {datetime.now().strftime('%Y-%m-%d')}\n")
        signals = []
        # TAQA
        p,c,s = self.get_gulf_stock_price('TAQA.AD','TAQA')
        if p: signals.append({'Asset':'TAQA (ADX)','Price':p,'7D_Change_pct':c,'Sentiment':s,'Signal':self.generate_signal(c,s)[0],'Reason':self.generate_signal(c,s)[1]})
        # MAD/AED
        r,c,s = self.get_fx_rate('MAD','AED')
        if r: signals.append({'Asset':'MAD/AED','Price':r,'7D_Change_pct':c,'Sentiment':s,'Signal':self.generate_signal(c,s)[0],'Reason':self.generate_signal(c,s)[1]})
        # MAD/SAR
        r,c,s = self.get_fx_rate('MAD','SAR')
        if r: signals.append({'Asset':'MAD/SAR','Price':r,'7D_Change_pct':c,'Sentiment':s,'Signal':self.generate_signal(c,s)[0],'Reason':self.generate_signal(c,s)[1]})
        if signals:
            df = pd.DataFrame(signals)
            print(df[['Asset','Price','7D_Change_pct','Signal','Reason']].to_string(index=False))
            df.to_csv(self.output_dir/f"signals_{datetime.now().strftime('%Y-%m-%d')}.csv", index=False)
            print(f"\n💾 Saved to output/")
        return signals

if __name__=="__main__": GulfSignalTracker().run()
