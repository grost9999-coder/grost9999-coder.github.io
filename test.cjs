const vm=require('vm'),fs=require('fs'),assert=require('assert');
const el={filters:{},find:{value:''},hits:{},more:{},reset:{},balance:{classList:{toggle(){}}},restore:{}};
for(let id of ['sales','food','fixed'])el[id]={value:'',validity:{valid:true},defaultValue:0,get valueAsNumber(){return +this.value}};
const buttons=['all','live','dev','brand'].map(show=>({dataset:{show},setAttribute(){}}));
const cards=JSON.parse(fs.readFileSync('products.json')).map(p=>({dataset:{group:p.store?'live':p.slug==='qiaoyu'?'brand':'dev'},textContent:p.name,focus(){}}));
const env={document:{getElementById:id=>el[id],querySelectorAll:s=>s==='[data-group]'?cards:buttons}};
vm.runInNewContext(fs.readFileSync('ui.js','utf8'),env);
const visible=()=>cards.filter(c=>!c.hidden).length;
assert.equal(visible(),6);el.more.onclick();assert.equal(visible(),21);
buttons[1].onclick();assert.equal(visible(),1);el.find.value='小芽';el.find.oninput();assert.equal(visible(),0);
buttons[0].onclick();assert.equal(visible(),1);
el.food.value='5500';el.fixed.value='1300';
for(const [n,v] of [['10000','NT$3,200'],['0','NT$-6,800'],['6800','NT$0'],['','請檢查金額']]){
 el.sales.value=n;el.sales.oninput();assert.equal(el.balance.textContent,v);
}
el.restore.onclick();assert.equal(el.balance.textContent,'NT$0');console.log('tests passed')
