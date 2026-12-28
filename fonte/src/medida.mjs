// Google Analytics do Firebase. Só é carregado depois que a pessoa liga as estatísticas de uso
import{initializeApp}from'firebase/app';
import{initializeAnalytics,isSupported,setAnalyticsCollectionEnabled,logEvent}from'firebase/analytics';
export const abre=async cfg=>{
  if(!await isSupported())return null;
  const an=initializeAnalytics(initializeApp(cfg,'medida'),{config:{send_page_view:false,allow_google_signals:false,allow_ad_personalization_signals:false}});
  return{liga:v=>setAnalyticsCollectionEnabled(an,v),evento:(n,p)=>logEvent(an,n,p)}};
