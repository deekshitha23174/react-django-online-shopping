import { useEffect, useState } from 'react';
import axios from 'axios';
import ProductCard from './ProductCard';
import '../css/ViewProducts.css';

function ViewProducts() {

    let [data, setData] = useState([]);

    useEffect(() => {

        let products_url = `${import.meta.env.VITE_API_BASE_URL}/product/product`;

        axios.get(products_url).then((resp) => {

            console.log(resp.data.results);
            

            setData(resp.data.results);

        }).catch((err) => {
            console.log("API ERROR:", err);

        });

    }, []);

    return (
        <div className='viewproducts'>
            <h2>View Products</h2>

            {
    data.map((prd) => {
        console.log("Product:", prd.prdname);
        console.log("Picture:", prd.picture);

        return (
            <ProductCard
                key={prd.id}
                proname={prd.prdname}
                pprice={prd.price}
                ppicture={prd.picture}
            />
        );
    })
}

        </div>
    );
}

export default ViewProducts;
