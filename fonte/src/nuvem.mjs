// Ponte com o Firebase: login e um documento por conta (usuarios/<conta>). Gera nuvem.js com nuvem.sh
import{initializeApp}from'firebase/app';
import{initializeAppCheck,getToken,ReCaptchaEnterpriseProvider}from'firebase/app-check';
import{initializeAuth,indexedDBLocalPersistence,browserLocalPersistence,browserPopupRedirectResolver,connectAuthEmulator,signInWithEmailAndPassword,createUserWithEmailAndPassword,sendEmailVerification,sendPasswordResetEmail,signInWithPopup,reauthenticateWithPopup,reauthenticateWithCredential,EmailAuthProvider,GoogleAuthProvider,signOut,deleteUser}from'firebase/auth';
import{getFirestore,connectFirestoreEmulator,doc,getDoc,deleteDoc,runTransaction,serverTimestamp}from'firebase/firestore/lite';
// se o reCAPTCHA não responder, desiste em 5 s e só tenta de novo depois de 1 minuto, em vez de segurar cada passo do login
// se o Google recusar o acesso, tenta de novo depois de 30 s. O padrão do SDK é travar por 1 dia, mesmo para uma pessoa de verdade
let pausa=0,recusado=false;const mudo=()=>new Error('reCAPTCHA sem resposta');
class Robo extends ReCaptchaEnterpriseProvider{async getToken(...a){if(Date.now()<pausa)throw mudo();let t;const e=new Promise((_,n)=>{t=setTimeout(()=>{pausa=Date.now()+6e4;n(mudo())},5000)});try{const r=await Promise.race([super.getToken(...a),e]);recusado=false;return r}catch(x){recusado=true;if(this._throttleData){this._throttleData=null;pausa=Math.max(pausa,Date.now()+3e4)}throw x}finally{clearTimeout(t)}}}
export const abre=async({emulador,recaptcha,...cfg})=>{
  const app=initializeApp(cfg);
  // App Check: só com a chave do reCAPTCHA em firebase.json. Precisa vir antes do login e do banco
  const ac=recaptcha&&!emulador&&initializeAppCheck(app,{provider:new Robo(recaptcha),isTokenAutoRefreshEnabled:true});
  const au=initializeAuth(app,{persistence:[indexedDBLocalPersistence,browserLocalPersistence],popupRedirectResolver:browserPopupRedirectResolver}),db=getFirestore(app);
  if(emulador){connectAuthEmulator(au,'http://127.0.0.1:9099',{disableWarnings:true});connectFirestoreEmulator(db,'127.0.0.1',8080)}
  await au.authStateReady();
  // e-mails e janela do Google na língua que está na tela, que pode mudar com o app aberto
  const lg=()=>{au.languageCode=document.documentElement.lang==='en'?'en':'pt-BR'};
  // o login com o Google espera esta autorização antes de abrir a janela. Sem ela pronta, o iPhone bloquearia a janela
  if(ac)await getToken(ac).catch(()=>{});
  // o banco responde "sem permissão" quando falta a confirmação do App Check: separa esse caso dos outros
  const robo=p=>p.catch(e=>{throw ac&&recusado&&e.code==='permission-denied'?Object.assign(new Error('robo'),{code:'robo'}):e});
  const D=uid=>doc(db,'usuarios',uid),google=()=>{const g=new GoogleAuthProvider;g.setCustomParameters({prompt:'select_account'});return g};
  const q=u=>u&&{uid:u.uid,email:u.email,nome:u.displayName||'',google:u.providerData.some(p=>p.providerId==='google.com')&&!u.providerData.some(p=>p.providerId==='password'),ok:u.emailVerified};
  const le=s=>s.exists()?s.data():null;
  return{
    quem:async()=>{const u=au.currentUser;if(u&&!u.emailVerified)await u.reload().catch(e=>{if(e.code!=='auth/network-request-failed')throw e});return q(au.currentUser)},
    entrar:async(m,s)=>q((await signInWithEmailAndPassword(au,m,s)).user),
    criar:async(m,s)=>{lg();const{user}=await createUserWithEmailAndPassword(au,m,s);sendEmailVerification(user).catch(()=>{});return q(user)},
    google:async()=>{lg();return q((await signInWithPopup(au,google())).user)},
    recuperar:async m=>{lg();try{await sendPasswordResetEmail(au,m)}catch(e){if(e.code!=='auth/user-not-found')throw e}},
    sair:()=>signOut(au),
    confirma:s=>{lg();return s?reauthenticateWithCredential(au.currentUser,EmailAuthProvider.credential(au.currentUser.email,s)):reauthenticateWithPopup(au.currentUser,google())},
    excluir:async uid=>{await robo(deleteDoc(D(uid)));await deleteUser(au.currentUser)},
    ler:async uid=>le(await robo(getDoc(D(uid)))),
    // f recebe o que está na nuvem e devolve o que gravar, ou null para não gravar
    troca:(uid,f)=>robo(runTransaction(db,async t=>{const a=le(await t.get(D(uid))),n=f(a);if(!n)return a;const rev=(a?.rev||0)+1;t.set(D(uid),{...n,rev,em:serverTimestamp()});return{...n,rev}}))
  }};
