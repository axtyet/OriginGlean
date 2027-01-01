// Source: https://github.com/fmz200/wool_scripts/blob/HEAD/Scripts/soda.js
let obj = JSON.parse($response.body);
obj.data.objects.forEach(item => {
  item.imageUrl = "https://raw.githubusercontent.com/axtyet/OriginGlean/main/upstream/wool_scripts/pic/rewrite/warm_water.png";
});
$done({body: JSON.stringify(obj)});
