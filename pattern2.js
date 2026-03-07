// process.stdout.write("hello")
// process.stdout.write("hello")
// let n = 5

// * * * * * 
// * * * * *
// * * * * *
// * * * * *
// * * * * *

// for(let i = 1; i<=n; i++){
//     for (let j = 1; j <=n; j++) {
//         process.stdout.write("* ")
//     }
//     console.log();
// }

// ----------------------------------

// * 
// * *
// * * *
// * * * *
// * * * * *

// for(let i=1; i<=n; i++){
//     for (let j = 1; j <=i; j++) {
//         process.stdout.write("* ")
//     }
//     console.log();
// }

// ----------------------------------------------

// A 
// A B
// A B C
// A B C D
// A B C D E


//  for(let i=1; i<=n; i++){
//     let char = 65
//     for (let j = 1; j <=i; j++) {
//         process.stdout.write(String.fromCharCode( char) +" ")
//         char++
//     }
//     console.log();
// }

//-----------------------------------------------------

// * * * * * 
// * * * *
// * * *
// * *
// *

// for(let i=1; i<=n; i++){
//     for (let j = n; j>=i; j--) {
//        process.stdout.write("* ")
//     }
//     console.log();
// }

//-------------------------------------------------
//         * 
//       * *
//     * * *
//   * * * *
// * * * * *

// for(let i=1; i<=n; i++){
//     for (let j = n; j>i; j--) {
//        process.stdout.write("  ")
//     }
//     for (let j = 1; j <=i; j++) {
//         process.stdout.write("* ")
//     }
     
//     console.log();
// }
//-----------------------------------------------------------------


//         *           * 
//           *      *
//               *
//          *       *
//       *             *

// let n =5

// for(let i = 1; i<=n; i++){
//     for(let j= 1; j<=n; j++){
//         // process.stdout.write ("* ");
//         if(i===j || i+j === n+1){
//              process.stdout.write ("* ");
//         }else{
//           process.stdout.write (" ") ;
//         }
//     }
//     console.log();
// }

//---------------------------------
// *           * 
//  *        *
//   *     *
//    *   *
//     *

// let n = 5

// for(let i =1; i<=n; i++){
//     for(let j = 1; j<=2*n-1; j++){
//         // process.stdout.write ("* ");
//         if(i==j || i+j == 2*n){
//              process.stdout.write ("* ");
//         }else{
//           process.stdout.write (" ") ;
//         }
//     }
//     console.log();
// }