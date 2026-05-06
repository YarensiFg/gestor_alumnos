document.addEventListener("DOMContentLoaded",()=>{
    const idMaestro = document.getElementById("idMaestro")
    const modalId = document.getElementById("modalId")
    const cancelarBtn = document.getElementById("cancelarBtn")
    cancelarBtn.addEventListener("click",()=>{
        modalId.style.display = "none"
    })
    const maestroTable = document.getElementById("maestrosTable")
    maestroTable.addEventListener("click",(event)=>{
        const target = event.target
        if (target.classList.contains("eliminarBtn")){
            let maestroId = target.dataset.maestroId
            idMaestro.value = maestroId
            modalId.style.display = "flex"
        }
    })
})