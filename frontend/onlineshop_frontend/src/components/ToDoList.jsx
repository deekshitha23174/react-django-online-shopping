
import '../css/ToDoList.css';
import { useState, useRef } from 'react';

function ToDoList() {

    let [items, setItems] = useState([]);
    let itemRef = useRef(null);

    let readitems = () => {
        let item = itemRef.current.value;

        if (item.trim() !== '') {
            setItems([...items, item]);
            itemRef.current.value = '';
        }
    };

    let removeitem = (idx) => {
        let filtered_items = items.filter((it, index) => {
            return index !== idx;
        });

        setItems(filtered_items);
    };

    return (
        <div className='todolist'>

            <div className='itementry'>
                <input ref={itemRef} type="text" />
                <button onClick={readitems}>Add</button>
            </div>

            <div className='itemdisplay'>
                {
                    items.map((it, idx) => {
                        return (
                            <div key={idx}>
                                <p>{it}</p>
                                <button onClick={() => removeitem(idx)}>
                                    X
                                </button>
                            </div>
                        );
                    })
                }
            </div>

        </div>
    );
}

export default ToDoList;
