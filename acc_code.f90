subroutine run_openacc(Z, n)
    implicit none
    
    ! Interface matching Python
    integer, intent(in) :: n
    real, dimension(n), intent(inout) :: Z
    
    integer :: i

    ! Debug print to prove we are here
    print *, "[Fortran] Starting OpenACC Kernel..."

    ! --- OpenACC Region ---
    ! 1. copy(Z): Moves data CPU -> GPU at start, and GPU -> CPU at end
    ! 2. parallel loop: Auto-generates the kernel for the GPU
    !$acc parallel loop copy(Z(1:n))
    do i = 1, n
        Z(i) = Z(i) ** 2.0
    end do
    !$acc end parallel loop

    print *, "[Fortran] Kernel Finished."

end subroutine run_openacc