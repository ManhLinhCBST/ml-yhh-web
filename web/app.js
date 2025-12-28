const FIELDS = [
  {key:"sleep_time", label:"Giờ ngủ", type:"select", options:[
    ["before_22","Trước 22h"],["22_23","22–23h"],["23_24","23–24h"],["after_24","Sau 24h"]
  ]},
  {key:"sleep_duration", label:"Thời lượng ngủ", type:"select", options:[
    ["lt_5","< 5h"],["5_6","5–6h"],["6_7","6–7h"],["gt_7","> 7h"]
  ]},
  {key:"sleep_quality", label:"Chất lượng ngủ", type:"select", options:[
    ["deep","Ngủ sâu"],["light","Ngủ nông"],["easy_wake","Dễ tỉnh"],["hard_sleep","Khó vào giấc"]
  ]},
  {key:"wake_feeling", label:"Cảm giác khi dậy", type:"select", options:[
    ["fresh","Tỉnh/khỏe"],["slightly_tired","Hơi mệt"],["tired","Mệt"],["head_heavy","Nặng đầu"]
  ]},

  {key:"day_energy", label:"Năng lượng ban ngày", type:"select", options:[
    ["alert","Tỉnh"],["up_down","Lên xuống"],["sleepy","Buồn ngủ"],["drained","Đuối"]
  ]},
  {key:"sunlight", label:"Ánh nắng", type:"select", options:[
    ["almost_none","Gần như không"],["low","Ít"],["medium","Vừa"],["high","Nhiều"]
  ]},
  {key:"work_rhythm", label:"Nhịp làm việc", type:"select", options:[
    ["office","Hành chính"],["shift_night","Ca/đêm"],["often_changes","Hay đổi"],["free","Tự do"]
  ]},

  {key:"dinner_time", label:"Giờ ăn tối", type:"select", options:[
    ["before_18","Trước 18h"],["18_19","18–19h"],["19_20","19–20h"],["after_20","Sau 20h"]
  ]},
  {key:"meal_rhythm", label:"Nhịp ăn", type:"select", options:[
    ["regular","Đều"],["skip_meals","Hay bỏ bữa"],["condense_1_2","Dồn 1–2 bữa"],["very_irregular","Rất thất thường"]
  ]},
  {key:"night_snack", label:"Ăn đêm", type:"select", options:[
    ["no","Không"],["sometimes","Thỉnh thoảng"],["often","Thường xuyên"]
  ]},
  {key:"after_meal", label:"Cảm giác sau ăn", type:"select", options:[
    ["light","Nhẹ"],["sleepy","Buồn ngủ"],["heavy","Nặng bụng"],["bloating","Chướng/đầy"]
  ]},

  {key:"stress_level", label:"Mức stress", type:"select", options:[
    ["low","Thấp"],["medium","Vừa"],["high","Cao"],["very_high","Rất cao"]
  ]},
  {key:"dominant_emotion", label:"Cảm xúc trội", type:"select", options:[
    ["stable","Ổn/đều"],["anxious","Lo"],["tense","Căng"],["irritable","Cáu"]
  ]},
  {key:"stress_pattern", label:"Mẫu stress", type:"select", options:[
    ["anxious","Lo"],["irritable","Cáu"],["numb","Tê/đơ"],["unclear","Không rõ"]
  ]},
  {key:"relax_ability", label:"Khả năng thư giãn", type:"select", options:[
    ["easy","Dễ"],["hard","Khó"],["very_hard","Rất khó"]
  ]},

  {key:"activity_level", label:"Mức vận động", type:"select", options:[
    ["low","Thấp"],["medium","Vừa"],["often","Thường xuyên"]
  ]},
  {key:"pain_area", label:"Đau/căng vùng", type:"select", options:[
    ["none","Không"],["neck_shoulder","Cổ-vai"],["back","Lưng"],["joints","Khớp"],["whole_body","Toàn thân"]
  ]},
  {key:"post_exercise", label:"Sau vận động", type:"select", options:[
    ["better","Dễ chịu"],["neutral","Không đổi"],["worse","Tệ hơn"]
  ]},
  {key:"work_load", label:"Tải công việc", type:"select", options:[
    ["mental","Chủ yếu trí óc"],["physical","Chủ yếu thể lực"],["balanced","Cân bằng"],["irregular","Thất thường"]
  ]},

  {key:"symptoms", label:"Triệu chứng (chọn) ", type:"symptoms"},
  {key:"age", label:"Tuổi", type:"number"},
  {key:"sex", label:"Giới tính", type:"select", options:[
    ["male","Nam"],["female","Nữ"]
  ]},
  {key:"not_ok_duration", label:"Thời gian không ổn", type:"select", options:[
    ["lt_3m","<3 tháng"],["3_6m","3–6 tháng"],["gt_6m",">6 tháng"]
  ]},
  {key:"recent_change", label:"Gần đây có thay đổi", type:"select", options:[
    ["no","Không"],["yes","Có"]
  ]},
  {key:"compliance", label:"Khả năng bám plan", type:"select", options:[
    ["easy","Dễ"],["need_effort","Cần cố gắng"],["hard","Khó"],["very_hard","Rất khó"]
  ]},
  {key:"barrier", label:"Rào cản", type:"select", options:[
    ["time","Thiếu thời gian"],["work","Công việc"],["family","Gia đình"],["habit","Thói quen"]
  ]},
  {key:"goal", label:"Mục tiêu", type:"select", options:[
    ["sleep","Ngủ"],["energy","Năng lượng"],["mind","Tâm trí"],["stability","Ổn định"]
  ]},
  {key:"chronic_flag", label:"Có bệnh mạn", type:"select", options:[
    ["none","Không"],["stable","Ổn định"],["treating","Đang điều trị"],["unstable_or_changed","Bất ổn/đang đổi"]
  ]},
  {key:"chronic_duration", label:"Thời gian bệnh mạn", type:"select", options:[
    ["lt_6m","<6 tháng"],["6_12m","6–12 tháng"],["gt_12m",">12 tháng"]
  ]},
];

const FLAGS = [
  ["chest_pain","Đau ngực"],["severe_shortness_breath","Khó thở nặng"],["fainting","Ngất/xỉu"],["stroke_signs","Dấu hiệu đột quỵ"],
  ["high_fever_3days","Sốt cao ≥3 ngày"],["bloody_stool","Đi ngoài ra máu"],["severe_allergy","Dị ứng nặng"],
];

const SYMPTOMS = [
  ["fatigue","Mệt mỏi"],
  ["bloating","Đầy hơi / chướng bụng"],
  ["cold_hot_sensitive","Nhạy lạnh/nóng"],
  ["resting_palpitations","Hồi hộp khi nghỉ"],
  ["frequent_minor_inflammation","Hay viêm vặt"],
  ["mind_unsettled","Tâm không yên / khó thư giãn"],
  ["brain_fog","Sương mù não / khó tập trung"],
  ["low_morning_energy","Sáng dậy uể oải"],
  ["afternoon_crash","Chiều hay tụt năng lượng"],
  ["constipation_like","Táo bón kiểu đời"],
  ["skin_irritation_like","Da dễ kích ứng"],
  ["low_libido_like","Giảm ham muốn"],
  ["muscle_stiffness","Cứng cơ / nhức mỏi"],
  ["poor_recovery","Khó hồi phục sau vận động"],
];

function el(tag, attrs={}, children=[]){
  const n = document.createElement(tag);
  Object.entries(attrs).forEach(([k,v])=>{
    if(k==="class") n.className=v;
    else if(k==="html") n.innerHTML=v;
    else n.setAttribute(k,v);
  });
  children.forEach(c=> n.appendChild(c));
  return n;
}

function buildForm(){
  const root = document.getElementById("form");
  root.innerHTML = "";
  for(const f of FIELDS){
    const wrap = el("div",{class:"field"});
    wrap.appendChild(el("label",{html:f.label}));
    let input;
    if(f.type==="select"){
      input = el("select",{id:f.key});
      for(const [val,lab] of f.options){
        input.appendChild(el("option",{value:val, html:lab}));
      }
    } else if(f.type==="symptoms"){
      input = el("div",{id:f.key, class:"grid"});
      for(const [val,lab] of SYMPTOMS){
        const row = el("label",{class:"check"});
        const cb = el("input",{type:"checkbox", value:val});
        row.appendChild(cb);
        row.appendChild(el("span",{html:lab}));
        input.appendChild(row);
      }
    } else if(f.type==="number"){
      input = el("input",{id:f.key, type:"number", min:"0", max:"120", value:"30"});
    } else {
      input = el("input",{id:f.key, type:"text", placeholder:""});
    }
    wrap.appendChild(input);
    root.appendChild(wrap);
  }
}

function buildFlags(){
  const root = document.getElementById("flags");
  root.innerHTML="";
  for(const [k,lab] of FLAGS){
    const w = el("label",{class:"chk"});
    const cb = el("input",{type:"checkbox", id:"flag_"+k});
    w.appendChild(cb);
    w.appendChild(document.createTextNode(" "+lab));
    root.appendChild(w);
  }
}

function collectPayload(){
  const payload = {};
  for(const f of FIELDS){
    const node = document.getElementById(f.key);
    if(!node) continue;
    if(f.key==="symptoms"){
      const checked = Array.from(node.querySelectorAll('input[type="checkbox"]:checked'))
        .map(cb=>cb.value);
      payload.symptoms = checked;
      continue;
    }
    if(f.type==="number"){
      payload[f.key] = Number(node.value||0);
    } else {
      payload[f.key] = node.value;
    }
  }
  return payload;
}

function collectFlags(){
  const flags = {};
  for(const [k,_] of FLAGS){
    flags[k] = document.getElementById("flag_"+k).checked;
  }
  return flags;
}

async function postJSON(url, body){
  const res = await fetch(url,{
    method:"POST",
    headers:{"Content-Type":"application/json"},
    body: JSON.stringify(body),
    credentials:"include",
  });
  const data = await res.json();
  if(!res.ok) throw new Error(data?.detail || "Request failed");
  return data;
}

function renderOutput(out){
  const root = document.getElementById("result");
  root.innerHTML = "";

  // small premium render: headline + key blocks + JSON collapsible
  const kpi = el("div",{class:"kpi"});
  if(out?.meta?.certainty !== undefined){
    kpi.appendChild(el("div",{class:"tag", html:`Certainty: ${(out.meta.certainty*100).toFixed(0)}%`}));
  }
  if(out?.meta?.core_version){
    kpi.appendChild(el("div",{class:"tag", html:`Core: ${out.meta.core_version}`}));
  }
  if(out?.meta?.run_type){
    kpi.appendChild(el("div",{class:"tag", html:`Run: ${out.meta.run_type}`}));
  }
  root.appendChild(kpi);

  // priorities
  if(out?.summary?.priorities?.length){
    const b = el("div",{class:"block"});
    b.appendChild(el("div",{class:"muted", html:"Ưu tiên trục"}));
    b.appendChild(el("pre",{html: out.summary.priorities.join("\n")}));
    root.appendChild(b);
  }

  // plan (if exists)
  if(out?.plan?.days?.length){
    const b = el("div",{class:"block"});
    b.appendChild(el("div",{class:"muted", html:"Lộ trình 7 ngày"}));
    for(const day of out.plan.days){
      const d = el("div",{class:"block"});
      d.appendChild(el("div",{html:`<b>${day.title || day.day || ""}</b>`}));
      if(day.items?.length){
        const ul = el("ul");
        for(const it of day.items){
          ul.appendChild(el("li",{html: it}));
        }
        d.appendChild(ul);
      }
      b.appendChild(d);
    }
    root.appendChild(b);
  }

  const details = el("details",{class:"jsonbox"});
  details.appendChild(el("summary",{html:"Xem output.json"}));
  details.appendChild(el("pre",{html: JSON.stringify(out,null,2)}));
  root.appendChild(details);
}

async function refreshPreview(){
  const p = collectPayload();
  document.getElementById("jsonPreview").textContent = JSON.stringify(p,null,2);
}

async function run(){
  const payload = collectPayload();
  await refreshPreview();
  const followup = document.getElementById("followup").checked;
  const include_details = document.getElementById("include_details").checked;
  const debug = document.getElementById("debug").checked;

  const tri = await postJSON("/api/triage",{flags: collectFlags()});
  const triBox = document.getElementById("triageResult");
  triBox.textContent = tri.message + (tri.hits?.length ? (" | " + tri.hits.join(", ")) : "");
  if(tri.has_red_flag){
    triBox.className = "note bad";
    return;
  } else {
    triBox.className = "note";
  }

  const res = await postJSON("/api/run",{
    followup,
    include_details,
    debug,
    input: payload,
    flags: collectFlags(),
  });
  if(res.blocked){
    // blocked by triage (server-side)
    return;
  }
  renderOutput(res.output);
}

async function loadHistory(){
  const root = document.getElementById("history");
  root.innerHTML = "";
  const res = await fetch("/api/runs",{credentials:"include"});
  const data = await res.json();
  if(!data?.runs?.length){
    root.appendChild(el("div",{class:"muted", html:"Chưa có lịch sử."}));
    return;
  }
  for(const r of data.runs){
    const b = el("div",{class:"block"});
    b.appendChild(el("div",{html:`<b>Run #${r.id}</b> • ${r.created_at} • followup=${r.followup}`}));
    const btn = el("button",{class:"btn secondary", html:"Xem"});
    btn.onclick = async ()=>{
      const rr = await fetch(`/api/runs/${r.id}`,{credentials:"include"});
      const dd = await rr.json();
      renderOutput(dd.output);
    };
    b.appendChild(btn);
    root.appendChild(b);
  }
}

document.addEventListener("DOMContentLoaded", ()=>{
  buildForm();
  buildFlags();
  document.getElementById("btnRun").onclick = ()=>run().catch(e=>alert(e.message));
  document.getElementById("btnHistory").onclick = ()=>loadHistory().catch(e=>alert(e.message));
  document.getElementById("btnTriage").onclick = ()=>postJSON("/api/triage",{flags:collectFlags()})
    .then(d=>{
      const box = document.getElementById("triageResult");
      box.textContent = d.message + (d.hits?.length ? (" | "+d.hits.join(", ")) : "");
      box.className = d.has_red_flag ? "note bad" : "note";
    }).catch(e=>alert(e.message));
  document.getElementById("form").addEventListener("change", refreshPreview);
  refreshPreview();
});
