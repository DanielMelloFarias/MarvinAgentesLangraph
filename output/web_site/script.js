// script.js

document.addEventListener('DOMContentLoaded', () => {
    // Lógica para o formulário de Newsletter
    const newsletterForm = document.querySelector('footer .newsletter-form form');
    if (newsletterForm) {
        newsletterForm.addEventListener('submit', (event) => {
            event.preventDefault();
            const emailInput = newsletterForm.querySelector('input[type="email"]');
            const nameInput = newsletterForm.querySelector('input[type="text"]');
            const email = emailInput.value;
            const name = nameInput ? nameInput.value : '';

            if (email) {
                // Simulação de envio para o backend
                console.log(`Inscrição na Newsletter: E-mail: ${email}, Nome: ${name}`);
                alert('Inscrição realizada com sucesso! (Simulado)');
                emailInput.value = '';
                if (nameInput) nameInput.value = '';
            } else {
                alert('Por favor, insira um e-mail válido.');
            }
        });
    }

    // Lógica para a barra de busca
    const searchBar = document.querySelector('.search-bar');
    if (searchBar) {
        const searchInput = searchBar.querySelector('input[type="text"]');
        const searchButton = searchBar.querySelector('button');

        searchButton.addEventListener('click', () => {
            const searchTerm = searchInput.value;
            if (searchTerm) {
                console.log(`Termo de busca: ${searchTerm}`);
                alert(`Buscando por: "${searchTerm}" (Simulado)`);
                // Aqui você integraria a lógica real de busca e atualização da UI
            } else {
                alert('Por favor, digite um termo para buscar.');
            }
        });

        searchInput.addEventListener('keypress', (event) => {
            if (event.key === 'Enter') {
                searchButton.click();
            }
        });
    }

    // Lógica para cards de notícia clicáveis (redirecionamento simulado)
    const newsCards = document.querySelectorAll('.news-card');
    newsCards.forEach(card => {
        card.addEventListener('click', () => {
            // Em um cenário real, você obteria o slug da notícia e navegaria
            alert('Redirecionando para a página de detalhes da notícia... (Simulado)');
            // window.location.href = '/noticia/slug-da-noticia';
        });
    });

    // Lógica para paginação (simulada)
    const pageButtons = document.querySelectorAll('.pagination .page-button');
    pageButtons.forEach(button => {
        button.addEventListener('click', () => {
            pageButtons.forEach(btn => btn.classList.remove('active'));
            button.classList.add('active');
            alert(`Navegando para a página ${button.textContent} (Simulado)`);
            // Aqui você integraria a lógica real de carregamento de notícias por página
        });
    });

    // Lógica para tags de categoria (filtro simulado)
    const categoryTags = document.querySelectorAll('.category-tag');
    categoryTags.forEach(tag => {
        tag.addEventListener('click', (event) => {
            event.stopPropagation(); // Evita que o clique no card pai seja acionado
            const category = tag.textContent;
            alert(`Filtrando por categoria: ${category} (Simulado)`);
            // Aqui você integraria a lógica real de filtro por categoria
        });
    });

    // Lógica para links de navegação (simulada)
    const navLinks = document.querySelectorAll('.main-nav a');
    navLinks.forEach(link => {
        link.addEventListener('click', (event) => {
            event.preventDefault(); // Previne o comportamento padrão do link
            alert(`Navegando para: ${link.textContent} (Simulado)`);
            // Em um cenário real, você navegaria para a rota correspondente
        });
    });
});
