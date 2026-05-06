document.addEventListener("DOMContentLoaded",()=>{
    const idClase = document.getElementById("idClase")
    const modalId = document.getElementById("modalId")
    const cancelarBtn = document.getElementById("cancelarBtn")
    cancelarBtn.addEventListener("click",()=>{
        modalId.style.display = "none"
    })
    const clasesTable = document.getElementById("clasesTable")
    clasesTable.addEventListener("click",(event)=>{
        const target = event.target
        if (target.classList.contains("eliminarBtn")){
            let clasesId = target.dataset.claseId
            idClase.value = clasesId
            modalId.style.display = "flex"
        }
    })
})