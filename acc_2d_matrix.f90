subroutine solve_matrix(Z, M, N)
    implicit none 

    integer, intent(in) :: M, N
    real, dimension(M, N), intent(inout) :: Z
     integer :: i, j 

     print *, "[Fortran] processing matrics of size:", M, "x", N

     !$acc parallel loop collapse(2) copy(Z(1:M, 1:N))
     do j = 1, N
        do i = 1, M
            Z(i,j) = Z(i,j) + 10.0 
        end do 
    end do 
    !$acc end parallel loop 

end subroutine solve_matrix 