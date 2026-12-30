import * as Cesium from "cesium";

export type FlythroughStop={longitude:number;latitude:number;height:number;headingDeg:number;pitchDeg:number;rollDeg?:number};

export function createFlythrough(viewer:Cesium.Viewer,stops:FlythroughStop[]){
 if(stops.length<2)throw new Error("At least two stops are required.");
 const positions=stops.map(s=>Cesium.Cartesian3.fromDegrees(s.longitude,s.latitude,s.height));
 const spline=new Cesium.CatmullRomSpline({times:positions.map((_,i)=>i/(positions.length-1)),points:positions});
 const clamp=(v:number)=>Math.max(0,Math.min(1,v));
 const smooth=(v:number)=>{const t=clamp(v);return t*t*(3-2*t);};
 const angle=(a:number,b:number,t:number)=>a+Cesium.Math.toDegrees(Cesium.Math.negativePiToPi(Cesium.Math.toRadians(b-a)))*t;
 return(progress:number)=>{
  const t=clamp(progress),scaled=t*(stops.length-1),i=Math.min(stops.length-2,Math.floor(scaled)),u=smooth(scaled-i);
  const a=stops[i],b=stops[i+1];
  viewer.camera.setView({destination:spline.evaluate(t),orientation:{
   heading:Cesium.Math.toRadians(angle(a.headingDeg,b.headingDeg,u)),
   pitch:Cesium.Math.toRadians(a.pitchDeg+(b.pitchDeg-a.pitchDeg)*u),
   roll:Cesium.Math.toRadians((a.rollDeg??0)+((b.rollDeg??0)-(a.rollDeg??0))*u)
  }});
  viewer.scene.requestRender();
 };
}

// Illustrative only: replace with surveyed waypoints and validate terrain/building clearance.
export const floripaExampleStops:FlythroughStop[]=[
 {longitude:-48.548,latitude:-27.595,height:14000,headingDeg:0,pitchDeg:-90},
 {longitude:-48.552,latitude:-27.590,height:4200,headingDeg:8,pitchDeg:-74},
 {longitude:-48.555,latitude:-27.587,height:950,headingDeg:12,pitchDeg:-55},
 {longitude:-48.551,latitude:-27.584,height:300,headingDeg:30,pitchDeg:-28},
 {longitude:-48.548,latitude:-27.594,height:170,headingDeg:50,pitchDeg:-18},
 {longitude:-48.565,latitude:-27.595,height:240,headingDeg:75,pitchDeg:-20}
];
