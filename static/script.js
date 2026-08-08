document.addEventListener("DOMContentLoaded", function () {

    const form = document.querySelector("form");

    if(form){

        form.addEventListener("submit", function(){

            const button = document.querySelector("button");

            button.innerHTML="Diagnosing...";

            button.disabled=true;

        });

    }

    const rows=document.querySelectorAll("table tr");

    rows.forEach(function(row,index){

        if(index%2==0){

            row.style.background="#f8f8f8";

        }

    });

});