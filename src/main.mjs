import React from 'react';import {createRoot} from 'react-dom/client';import {mount} from './app.mjs';mount(React,App=>createRoot(document.getElementById('root')).render(React.createElement(App)));
