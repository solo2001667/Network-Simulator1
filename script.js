const btn = document.getElementById('predictBtn');
const throughputEl = document.getElementById('throughput');
const statusEl = document.getElementById('status');

btn.addEventListener('click', async (e) => {
  e.preventDefault();
  statusEl.innerText = 'جاري التنبؤ...';
  throughputEl.innerText = '-';
  btn.disabled = true;

  const payload = {};
  ["latitude","longitude","movingSpeed","compassDirection","mobility_walking","mobility_driving",
  "trajectory_ACW","trajectory_CW","abstractSignalStr","lte_rssi","lte_rsrp",
  "lte_rsrq","lte_rssnr","nr_ssRsrp","nr_ssRsrq","nr_ssSinr"].forEach(id=>{
    payload[id] = parseFloat(document.getElementById(id).value)||0;
  });

  try {
    const res = await fetch('/predict', {
      method:'POST',
      headers:{'Content-Type':'application/json'},
      body: JSON.stringify(payload)
    });

    if(!res.ok) throw new Error('خطأ في الخادم');

    const data = await res.json();
    throughputEl.innerText = Number(data.throughput).toFixed(2);
    statusEl.innerText = 'تم التنبؤ بنجاح.';
  } catch(err) {
    console.error(err);
    statusEl.innerText = 'فشل التنبؤ: ' + err.message;
  } finally {
    btn.disabled = false;
  }
});
