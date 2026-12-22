// 期限を過ぎたセールの表示を切り替える
for(const e of document.querySelectorAll('[data-sale-end]'))if(Date.now()>Date.parse(e.dataset.saleEnd)){e.classList.add('ended');e.textContent='approx' in e.dataset?'セール終了の見込み':'セール終了'}
