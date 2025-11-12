## Цель работы:

Дописать интерфейс на PyQt для приложенного кода
Реализовать возможность поиска калорийности продуктов по названию или штрихкоду

1.	Импортируем нужные библиотеки и подключаемся к базе

 <img width="875" height="324" alt="image" src="https://github.com/user-attachments/assets/ec3b047f-1ed4-48da-984d-af54d9f08bbc" />


2.	Функция получает данные по штрихкоду 

 <img width="974" height="240" alt="image" src="https://github.com/user-attachments/assets/51197d63-246b-4801-b70b-e8403e451fdb" />


3.	Поиск продуктов по названию (в идеале)
   
<img width="873" height="426" alt="image" src="https://github.com/user-attachments/assets/b5f26c1c-88b0-4e19-b0e7-90aaea231f3f" />

 
4.	Извлекает данные о питательной ценности

 <img width="974" height="474" alt="image" src="https://github.com/user-attachments/assets/6cf5932e-cb20-4601-9c53-dac829a87107" />


5.	Создаем виджет на PyQt6

 <img width="747" height="270" alt="image" src="https://github.com/user-attachments/assets/4af07bad-026f-4765-957d-cb7f50db41a4" />


6.	Создаем интерфейс, строку с элементами (Поле ввода для штрихкода, выпадающий список режимов поиска, кнопка поиска), показываем, что поиск по названию пока не работает, создаем область результатов

 <img width="974" height="672" alt="image" src="https://github.com/user-attachments/assets/2c66ee8a-4239-4c59-8615-b210706b8eae" />


7.	Метод обрабатывает поисковый запрос пользователя ( Получение и проверка ввода, проверка режима поиска, выполнение поиска и обработка результатов)

 <img width="974" height="643" alt="image" src="https://github.com/user-attachments/assets/0658985b-c561-4edd-bccd-99b09a81c2a3" />


8.	 Метод должен форматировать информацию о продукте в HTML

 <img width="974" height="502" alt="image" src="https://github.com/user-attachments/assets/f9dfaf27-cad3-4f48-b845-93571c97616f" />


9.	Запускаем код

 <img width="523" height="252" alt="image" src="https://github.com/user-attachments/assets/c9ee075a-2181-47c0-9c6d-cdb93e91897b" />


## Выводы:

Было создано приложение с графическим интерфейсом для поиска информации о пищевой ценности продуктов через API Open Food Facts. Программа позволяет находить продукты по штрихкоду и отображать их калорийность и состав БЖУ (белки, жиры, углеводы).
