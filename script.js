function filterCards(){
 const q=document.getElementById('search').value.toLowerCase();
 document.querySelectorAll('.job-card').forEach(card=>{
   card.style.display=card.dataset.search.includes(q)?'':'none';
 });
}
