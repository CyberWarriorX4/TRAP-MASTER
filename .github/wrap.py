import json, pathlib, shutil
def put(p, s):
    p = pathlib.Path(p); p.parent.mkdir(parents=True, exist_ok=True); p.write_text(s)
for web in ("native/desktop/web", "native/android/app/src/main/assets"):
    shutil.copytree("assets", web + "/assets")
    shutil.copy("index.html", web + "/index.html")
put("native/desktop/package.json", json.dumps({
    "name": "trap-master", "version": "1.0.0", "author": "CyberWarriorX4", "main": "main.cjs",
    "devDependencies": {"electron": "^40.0.0", "electron-builder": "^26.0.0"},
    "build": {"appId": "game.trapmaster.impossible", "productName": "Trap Master", "files": ["main.cjs", "web/**"]}}))
put("native/desktop/main.cjs", """const {app,BrowserWindow,protocol,net}=require('electron')
const path=require('node:path'),{pathToFileURL}=require('node:url')
protocol.registerSchemesAsPrivileged([{scheme:'game',privileges:{standard:true,secure:true,supportFetchAPI:true}}])
app.whenReady().then(()=>{
 const root=path.join(__dirname,'web')
 protocol.handle('game',req=>{
  const file=path.join(root,decodeURIComponent(new URL(req.url).pathname))
  return file.startsWith(root+path.sep)?net.fetch(pathToFileURL(file).toString()):new Response(null,{status:404})
 })
 const win=new BrowserWindow({title:'Trap Master',width:1280,height:720,useContentSize:true,autoHideMenuBar:true,backgroundColor:'#090a20',webPreferences:{sandbox:true}})
 win.loadURL('game://local/index.html')
})
app.on('window-all-closed',()=>app.quit())
""")
put("native/android/settings.gradle", """pluginManagement { repositories { google(); mavenCentral(); gradlePluginPortal() } }
dependencyResolutionManagement { repositories { google(); mavenCentral() } }
rootProject.name = 'TrapMaster'
include ':app'
""")
put("native/android/gradle.properties", "android.useAndroidX=true\n")
put("native/android/app/build.gradle", """plugins { id 'com.android.application' version '8.9.2' }
android {
    namespace 'game.trapmaster.impossible'
    compileSdk 36
    defaultConfig {
        applicationId 'game.trapmaster.impossible'
        minSdk 26
        targetSdk 36
        versionCode 1
        versionName '1.0'
    }
}
dependencies { implementation 'androidx.webkit:webkit:1.12.1' }
""")
put("native/android/app/src/main/AndroidManifest.xml", """<manifest xmlns:android="http://schemas.android.com/apk/res/android">
 <application android:label="Trap Master" android:theme="@android:style/Theme.Material.NoActionBar">
  <activity android:name=".MainActivity" android:exported="true" android:configChanges="orientation|screenSize|smallestScreenSize|keyboardHidden|uiMode">
   <intent-filter>
    <action android:name="android.intent.action.MAIN"/>
    <category android:name="android.intent.category.LAUNCHER"/>
   </intent-filter>
  </activity>
 </application>
</manifest>
""")
put("native/android/app/src/main/java/game/trapmaster/impossible/MainActivity.java", """package game.trapmaster.impossible;
import android.app.Activity;
import android.os.Bundle;
import android.webkit.*;
import androidx.webkit.WebViewAssetLoader;
public final class MainActivity extends Activity {
 private WebView game;
 @Override protected void onCreate(Bundle state){
  super.onCreate(state);
  game=new WebView(this);
  game.setBackgroundColor(0xff090a20);
  setContentView(game);
  game.getSettings().setJavaScriptEnabled(true);
  game.getSettings().setDomStorageEnabled(true);
  WebViewAssetLoader files=new WebViewAssetLoader.Builder().addPathHandler("/assets/",new WebViewAssetLoader.AssetsPathHandler(this)).build();
  game.setWebViewClient(new WebViewClient(){
   @Override public WebResourceResponse shouldInterceptRequest(WebView v,WebResourceRequest r){return files.shouldInterceptRequest(r.getUrl());}
  });
  game.loadUrl("https://appassets.androidplatform.net/assets/index.html");
 }
 @Override protected void onPause(){game.onPause();game.pauseTimers();super.onPause();}
 @Override protected void onResume(){super.onResume();game.onResume();game.resumeTimers();}
}
""")
