const abrirTagEvento = document.getElementById('admin-evento-adicionar-tag');
const dialogTagEvento = document.getElementById('admin-evento-tag-dialog');
const formularioTagEvento = document.getElementById('admin-evento-tag-form');
const selecionarTagEvento = document.getElementById('id_tag');

if (abrirTagEvento && dialogTagEvento && formularioTagEvento && selecionarTagEvento) {
    const erroTagEvento = document.getElementById('admin-evento-tag-erro');
    const nomeTagEvento = document.getElementById('admin-evento-nome-tag');

    abrirTagEvento.addEventListener('click', (event) => {
        event.preventDefault();
        erroTagEvento.hidden = true;
        dialogTagEvento.showModal();
        nomeTagEvento.focus();
    });

    document.getElementById('admin-evento-tag-cancelar').addEventListener('click', () => {
        dialogTagEvento.close();
    });

    formularioTagEvento.addEventListener('submit', async (event) => {
        event.preventDefault();
        erroTagEvento.hidden = true;

        try {
            const resposta = await fetch(formularioTagEvento.action, {
                method: 'POST',
                body: new FormData(formularioTagEvento),
                credentials: 'same-origin',
                headers: { Accept: 'application/json' },
            });
            const dados = await resposta.json();
            if (!resposta.ok) {
                throw new Error(dados.errors?.[0] || 'Não foi possível adicionar a tag.');
            }

            const opcao = new Option(dados.nome, dados.id, true, true);
            selecionarTagEvento.add(opcao);
            formularioTagEvento.reset();
            dialogTagEvento.close();
        } catch (error) {
            erroTagEvento.textContent = error.message || 'Não foi possível adicionar a tag.';
            erroTagEvento.hidden = false;
        }
    });
}
