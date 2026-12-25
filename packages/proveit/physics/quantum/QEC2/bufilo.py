from proveit import (
        b, e, f, i, l, n, s, A, B, D, G, equality_prover,
        Function, Literal, NamedExprs, Operation, prover,
        relation_prover, TransRelUpdater)
from proveit.logic import (
        And, Equals, InSet, SetMembership,
        SetNonmembership)
from proveit.logic.sets import Disjoint, Set
from proveit.numbers import Complex, Integer, Natural, Real


class BufiloSetsLiteral(Literal):
    '''
    BufiloSetsLiteral() (formatted as BUFS in outputs) represents
    the set of possible BUFILOs (standing for Bad Undetectable
    Fault-Induced Logical Operator) across a surface code. A BUFILO
    is itself a set of faults, the combination of which produce the
    equivalent of a logical operator L. The sets of interest can
    eventually be parameterized to specify a logical operator
    L, the logical operator L_{perp} with which it anti-commutes,
    and/or the specific QEC system of interest.

    'BufiloSets' is then defined in the QEC2 common notebook as
    BufiloSets = BufiloSetsLiteral().
    '''

    # the literal string for representing the BufiloSets
    def __init__(self, *, styles=None):
        Literal.__init__(self, string_format='BUFS', 
                         latex_format=r'\textsc{bufs}',
                         styles=styles)

    def membership_object(self, element):
        from . import BufiloSetsMembership
        return BufiloSetsMembership(element, self)


class BufiloSetsMembership(SetMembership):
    '''
    Defines methods that apply to membership in the set of all
    BUFILOs.

    UNDER CONSTRUCTION, with the code below borrowed from the
    logic/sets/Union class and serving as a placeholder.
    '''

    def __init__(self, element, domain):
        SetMembership.__init__(self, element, domain)

    # def side_effects(self, judgment):
    #     '''
    #     TBA.
    #     '''
    #     yield self.unfold

    @equality_prover('defined', 'define')
    def definition(self, **defaults_config):
        '''
        From [b in BUFS], deduce and return the equality

            [b in BUFS] = 
            [b in ERRS AND H(b)=EmptySet AND A_{l}(b)=1]

        where H is the CheckFunction and A is the ActionFunction.
        '''

        from . import bufs_membership_def
        _b_sub = self.element
        return bufs_membership_def.instantiate(
                {b: _b_sub}, auto_simplify=False)

    def as_defined(self):
        '''
        From [b in BUFS], return the expression (NOT a Judgment):

            [b in ERRS AND H(b)=EmptySet AND A_{l}(b)=1]

        where H is the CheckFunction and A is the ActionFunction.
        '''
        from proveit.logic import And, Equals
        from proveit.logic.sets import EmptySet
        from proveit.numbers import one
        from . import _ell, ActionFunction, CheckFunction, Errors
        element = self.element
        return And(InSet(element, Errors),
                   Equals(CheckFunction(element), EmptySet),
                   Equals(ActionFunction(_ell, element), one))

    @prover
    def unfold(self, **defaults_config):
        '''
        From [b in BUFS], deduce and return the Judgment:

            [b in ERRS AND H(b)=EmptySet AND A_{l}(b)=1]

        where H is the CheckFunction and A is the ActionFunction.
        '''
        from . import bufs_membership_unfolding
        _b_sub = self.element
        return bufs_membership_unfolding.instantiate(
            {b: _b_sub}, auto_simplify=False)

    @prover
    def conclude(self, **defaults_config):
        '''
        From [b in BUFS], and knowing or assuming that 

            [b in ERRS AND H(b)=EmptySet AND A_{l}(b)=1]

        where H is the CheckFunction and A is the ActionFunction,
        derive and return self (as a Judgment).
        '''
        from . import bufs_membership_folding
        _b_sub = self.element
        return bufs_membership_folding.instantiate({b: _b_sub})


class IrreducibleBufiloSetsLiteral(Literal):
    '''
    IrreducibleBufiloSetsLiteral() (formatted as iBUFS in outputs)
    represents the set of possible irreducible BUFILOs (standing for
    Bad Undetectable Fault-Induced Logical Operator) across a surface
    code. A BUFILO is itself a set of faults, the combination of which
    produce the equivalent of a logical operator L. An irreducible
    BUFILO is a BUFILO that does not properly contain another BUFILO
    as a subset and does not contain any homologically trivial loops.
    
    The sets of interest can eventually be parameterized to specify a
    specific logical operator L, the logical operator L_{perp} with
    which it anti-commutes, and/or the specific QEC system of interest.

    'IrreducibleBufiloSets' is then defined in the QEC2 common
    notebook as IrreducibleBufiloSets = IrreducibleBufiloSetsLiteral().
    '''

    # the literal string for representing the IrreducibleBufiloSets
    def __init__(self, *, styles=None):
        Literal.__init__(self, string_format='iBUFS', 
                         latex_format=r'i\textsc{bufs}',
                         styles=styles)

    def membership_object(self, element):
        from . import IrreducibleBufiloSetsMembership
        return IrreducibleBufiloSetsMembership(element, self)

    @equality_prover('defined', 'define')
    def definition(self, **defaults_config):
        '''
        Deduce and return 
            iBUFS = 
            [b | b in BUFS
                 AND (NotExists(b' in BUFS) s.t. b' subset b].

        That is, iBUFS is the set of BUFS each of which has no BUF
        as a proper subset.
        '''

        from . import irreducible_bufs_def
        return irreducible_bufs_def


class IrreducibleBufiloSetsMembership(SetMembership):
    '''
    Defines methods that apply to membership in the set of all
    irreducible BUFILOs, iBUFS.

    UNDER CONSTRUCTION, with the code below borrowed from the
    logic/sets/Union class and serving as a placeholder.
    '''

    def __init__(self, element, domain):
        SetMembership.__init__(self, element, domain)

    # def side_effects(self, judgment):
    #     '''
    #     TBA.
    #     '''
    #     yield self.unfold

    @equality_prover('defined', 'define')
    def definition(self, **defaults_config):
        '''
        From [b in iBUFS], deduce and return the equality

            [b in iBUFS] = 
            [b in BUFS AND NotExists(b' in BUFS [b' subset b])]

        where the BufiloSets BUFS class is defined above.
        '''

        from . import irreducible_bufs_membership_def
        _b_sub = self.element
        return irreducible_bufs_membership_def.instantiate(
                {b: _b_sub}, auto_simplify=False)

    def as_defined(self):
        '''
        From [b in iBUFS], return the expression (NOT a Judgment):

            [b in BUFS AND NotExists(b' in BUFS [b' subset b])]

        where the BufiloSets BUFS class is defined above.
        '''
        from proveit.logic import And, NotExists
        from proveit.logic.sets import SubsetProper
        # from proveit.numbers import one
        from . import b_prime, BufiloSets
        element = self.element
        return And(InSet(element, BufiloSets),
                   NotExists(b_prime, SubsetProper(b_prime, element),
                             domain=BufiloSets))

    @prover
    def unfold(self, **defaults_config):
        '''
        From [b in iBUFS], deduce and return the Judgment:

            [b in BUFS AND NotExists(b' in BUFS [b' subset b])]

        where the BufiloSets BUFS class is defined above.
        '''
        from . import irreducible_bufs_membership_unfolding
        _b_sub = self.element
        return irreducible_bufs_membership_unfolding.instantiate(
            {b: _b_sub}, auto_simplify=False)

    @prover
    def conclude(self, **defaults_config):
        '''
        From self = [b in iBUFS], and knowing or assuming that 

            [b in BUFS AND NotExists(b' in BUFS [b' subset b])]

        where the BufiloSets BUFS class is defined above, derive and
        return self (as a Judgment).
        '''
        from . import irreducible_bufs_membership_folding
        _b_sub = self.element
        return irreducible_bufs_membership_folding.instantiate({b: _b_sub})


class MalignantSetsLiteral(Literal):
    '''
    MalignantSetsLiteral() (formatted as MALS in outputs) represents
    the set of possible "malignant sets." A malignant set is a specific
    set of faults that causes a quantum error correction system to 
    suffer a logical failure. In Beverland's notation, a malignant
    set e is a set of faults such that H(e+c)=0 while A(e+c)≠0, where
    H is the check matrix, A is the action matrix, and c = C(sigma)
    is the correction provided by the decoding algorithm C.

    As in the case of BUFILO sets, the malignant sets of interest can
    eventually be parameterized to specify a QEC of interest.
    '''

    # The literal string for representing the malignant sets
    def __init__(self, *, styles=None):
        Literal.__init__(self, string_format='MALS', 
                         latex_format=r'\textsc{mals}',
                         styles=styles)


class Weight(Function):
    '''
    Weight(e), appearing as w(e) in outputs, represents the weight
    of error e, where error e consists of a set of faults. When
    e is represented as a vector over the 2-element finite field F,
    the weight is equivalent to the Hamming weight of the vector e.
    '''

    # the literal operator for the Weight operation
    _operator_ = Literal(
            string_format='w',
            latex_format=r'w\!', theory=__file__)

    def __init__(self, e, *, styles=None):
        '''
        Create Weight(e), the weight of error or fault set 'e'.
        '''
        Function.__init__(
                self, Weight._operator_, e, styles=styles)

    @equality_prover('shallow_simplified', 'shallow_simplify')
    def shallow_simplification(self, *, must_evaluate=False,
                               **defaults_config):
        '''
        Returns a proven simplification equation for this Weight
        expression assuming its operand has been simplified.
        
        Originally implemented to handles the following Weight
        expression "simplification":

             1. w(A U B) = w(A) + w(B) for Disjoint(A, B)

        but later decided not to make that an automatic simplification,
        and created a separate distribution_over_union() method instead.

        Left the shell of the shallow_simplification() method here for
        future development.

        '''
        expr = self
        # for convenience in updating our equation,
        # beginning with self = self
        eq = TransRelUpdater(expr)

        # (1) w(A U B) = w(A) + w(B) for Disjoint(A,B)
        # from proveit.logic.sets import Union
        # if isinstance(self.operand, Union):
        #     from proveit.logic.sets import Disjoint
        #     if Disjoint(*self.operand.operands).readily_provable():
        #         from proveit.physics.quantum.QEC2 import weight_additivity
        #         _A_sub = expr.operand.operands
        #         _n_sub = _A_sub.num_elements()
        #         expr = eq.update(weight_additivity.instantiate(
        #                     {n:_n_sub, A:_A_sub}))

        return eq.relation # Might be just [self = self]

    @equality_prover('distributed_over_union', 'distribute_over_union')
    def distribution_over_union(self, **defaults_config):
        '''
        Distribute a Weight(A U B) expression across its (binary)
        Union operand, returning an equality between the original
        expression and a sum of weights, as follows:

            1. The general case:
               w(A U B) = w(A) + w(B) - w(A n B)

            2. If Disjoint(A, B):
               w(A U B) = w(A) + w(B)
        
        Currently implemented only for the binary case, but could
        be generalized.
        '''
        from proveit.logic.sets import Union
        if (not isinstance(self.operand, Union)
            or not self.operand.operands.is_double()):
            raise ValueError(
                f"Weight.distribution_over_union() implemented only for "
                f"Weight() operation on a binary Union expression, but "
                f"received the expression: {self}.")

        _A_sub = self.operand.operands[0]
        _B_sub = self.operand.operands[1]
        if Disjoint(_A_sub, _B_sub).readily_provable():
            from proveit.physics.quantum.QEC2 import (
                    binary_disjoint_weight_additivity)
            return binary_disjoint_weight_additivity.instantiate(
                    {A:_A_sub, B:_B_sub})

        # Else return the more general case
        from proveit.physics.quantum.QEC2 import binary_weight_additivity
        return binary_weight_additivity.instantiate(
                {A:_A_sub, B:_B_sub})

        # raise NotImplementedError(
        #     f"Weight.distribution_over_union() not yet implemented for "
        #     f"the case of {self}. ")



    @relation_prover
    def deduce_in_number_set(self, number_set, **defaults_config):
        '''
        Attempt to prove that the given Weight expression is in the
        given number set number_set using the basic weight-defining
        set theorem. Weight(e) is always a Natural, and thus Weight(e)
        is also an Integer, a Real, and a Complex.
        '''
        
        if number_set in {Complex, Integer, Natural, Real}:
            from proveit.physics.quantum.QEC2 import weight_in_natural
            _A_sub = self.operand
            weight_in_natural_inst = weight_in_natural.instantiate({A:_A_sub})
            if number_set == Natural:
                return weight_in_natural_inst
            return InSet(self, number_set).prove()

        raise NotImplementedError(
            f"'Weight.deduce_in_number_set()' on {self} not "
            f"implemented for the {number_set} set. Remember that "
            f"Weight(e) is always a Natural number.")

    def readily_provable_number_set(self):
        '''
        Return the most restrictive number set we can readily
        prove contains the evaluation of this Weight operation.
        Generally, the most restrictive set is the set of Natural,
        but for an operand that is provably not the EmptySet, the
        most restrictive set would be the set NaturalPos.
        '''
        from proveit.logic import NotEquals
        from proveit.logic.sets import EmptySet
        from proveit.numbers import Natural, NaturalPos
        if NotEquals(self.operand, EmptySet).readily_provable():
            return NaturalPos
        return Natural


class FaultsLiteral(Literal):
    '''
    FaultsLiteral() (formatted as FAULTS in outputs) represents the
    set of possible faults across a QEC system. An error e consists
    of a set of such faults, and as described elsewhere, a BUFILO is
    a special set of such faults.

    See BufiloSetsLiteral class above for further description of the
    related BUFILO sets.

    'Faults' is then defined in the QEC2 common notebook as
    Faults = FaultsLiteral().
    '''

    # the literal string for representing the set of Faults
    def __init__(self, *, styles=None):
        Literal.__init__(
            self, string_format='FAULTS', 
            latex_format=r'\textsc{faults}',
            styles=styles)

    def membership_object(self, element):
        from . import FaultsMembership
        return FaultsMembership(element, self)


class FaultsMembership(SetMembership):
    '''
    Defines methods that apply to membership in the set Faults of all
    faults.

    UNDER CONSTRUCTION.
    '''

    def __init__(self, element, domain):
        SetMembership.__init__(self, element, domain)

    # def side_effects(self, judgment):
    #     '''
    #     TBA.
    #     '''
    #     yield self.unfold

    @equality_prover('defined', 'define')
    def definition(self, **defaults_config):
        '''
        From self = [f in FAULTS], deduce and return ... what?
        '''
        raise NotImplementedError(
            "Sorry! FaultsMembership.definition() not yet implemented.")

    def as_defined(self):
        '''
        From self = [f in FAULTS], deduce and return ... what?
        '''
        raise NotImplementedError(
            "Sorry! FaultsMembership.definition() not yet implemented.")

    @prover
    def unfold(self, **defaults_config):
        '''
        From self = [f in FAULTS], deduce and return ... what?
        '''
        raise NotImplementedError(
            "Sorry! FaultsMembership.definition() not yet implemented.")

    @prover
    def conclude(self, **defaults_config):
        '''
        From self = [f in FAULTS], and knowing or assuming that 

            [f in e, for some error e in ERRS]

        derive and return self.
        '''
        raise NotImplementedError(
            "Sorry! FaultsMembership.definition() not yet implemented.")


class ErrorsLiteral(Literal):
    '''
    ErrorsLiteral() (formatted as ERRS in outputs) represents the set
    of all possible errors across a QEC system, with an error simply
    being a set of faults.

    'Errors' is then defined in the QEC2 common notebook as
    Errors = ErrorsLiteral().

    The Errors class is a convenience to help facilitate expressiveness.
    One might use [e in Errors], for example, but often one could
    instead simply directly consider a set {f1, f2, ..., fn} of faults.
    '''

    # the literal string for representing the set of Errors
    def __init__(self, *, styles=None):
        Literal.__init__(
            self, string_format='ERRS', 
            latex_format=r'\textsc{errs}',
            styles=styles)

    def membership_object(self, element):
        from . import ErrorsMembership
        return ErrorsMembership(element, self)


class ErrorsMembership(SetMembership):
    '''
    Defines methods that apply to membership in the set of all
    errors, Errors. An error e is simply a set of faults.

    UNDER CONSTRUCTION, with the code below borrowed from the
    logic/sets/Union class and serving as a placeholder.
    '''

    def __init__(self, element, domain):
        SetMembership.__init__(self, element, domain)

    # def side_effects(self, judgment):
    #     '''
    #     TBA.
    #     '''
    #     yield self.unfold

    @equality_prover('defined', 'define')
    def definition(self, **defaults_config):
        '''
        From self = [e in ERRS], deduce and return the equality

            [e in ERRS] = 
            [Exists_{n in Natural} Exists_{f1, ..., fn in FAULTS}
                (e = {f1, ..., fn})]

        where FAULTS is the set of all faults.
        '''

        from . import errors_membership_def
        _e_sub = self.element
        return errors_membership_def.instantiate(
                {e: _e_sub}, auto_simplify=False)

    def as_defined(self):
        '''
        From self = [e in ERRS], return the expression (NOT a Judgment):

            [Exists_{n in Natural} Exists_{f1, ..., fn in FAULTS}
                (e = {f1, ..., fn})]

        where FAULTS is the set of all faults.
        '''
        from proveit.logic import Exists
        from . import f_one_to_n, Faults
        element = self.element
        return Exists(n, Exists((f_one_to_n),
               Equals(element, Set(f_one_to_n)),
               domain=Faults), domain=Natural)

    @prover
    def unfold(self, **defaults_config):
        '''
        From self = [e in ERRS], deduce and return the Judgment:

            [Exists_{n in Natural} Exists_{f1, ..., fn in FAULTS}
                (e = {f1, ..., fn})]

        where FAULTS is the set of all faults.
        '''
        from . import errors_membership_unfolding
        _e_sub = self.element
        return errors_membership_unfolding.instantiate(
            {e: _e_sub}, auto_simplify=False)

    @prover
    def conclude(self, **defaults_config):
        '''
        From self = [e in ERRS], and knowing or assuming that 

            [Exists_{n in Natural} Exists_{f1, ..., fn in FAULTS}
                (e = {f1, ..., fn})]

        where FAULTS is the set of all faults, derive and return
        self.

        OR, from self = [{f1,...,fn} in ERRS], and knowing or assuming
        that

            f1, ..., fn in FAULTS,

        derive and return self.
        '''
        element = self.element

        if isinstance(element, Set):
            # try the following, thinking we have a set of Faults
            from . import fault_set_is_error
            _f_sub = element.operands
            _n_sub = _f_sub.num_elements()
            return fault_set_is_error.instantiate(
                    {n:_n_sub, f:_f_sub})

        # Else we have something else more general
        from . import errors_membership_folding
        return errors_membership_folding.instantiate({e: element})



class SyndromesLiteral(Literal):
    '''
    SyndromesLiteral() (formatted as mathcal{S} in outputs) represents
    the set of all possible syndromes, equivalent to the power set of
    the set of all detectors.
    This might eventually need to be generalized to a function 
    parameterized with an operator type, etc.
    '''
    # the literal string for representing the set of Syndromes
    def __init__(self, *, styles=None):
        Literal.__init__(
            self, string_format='Syndromes', 
            latex_format=r'\mathcal{S}',
            styles=styles)

    def membership_object(self, element):
        from . import SyndromesMembership
        return SyndromesMembership(element, self)


class SyndromesMembership(SetMembership):
    '''
    Defines methods that apply to membership in the set of all
    Syndromes, where a Syndrome is a subset of the set of Detectors.

    UNDER CONSTRUCTION
    '''

    def __init__(self, element, domain):
        SetMembership.__init__(self, element, domain)

    # def side_effects(self, judgment):
    #     '''
    #     TBA.
    #     '''
    #     yield self.unfold

    @equality_prover('defined', 'define')
    def definition(self, **defaults_config):
        '''
        From self = [s in Syndromes], deduce and return
        
            [s in Syndromes] = [s ⊆ Detectors]
        '''
        element = self.element

        from . import syndromes_membership_def
        return syndromes_membership_def.instantiate(
                {s:element})

    def as_defined(self):
        '''
        From self = [s in Syndromes], construct and return the
        expression (NOT a Judgment):
        
            [s ⊆ Detectors]
        '''
        element = self.element

        from . import Detectors
        from proveit.logic.sets import SubsetEq

        return SubsetEq(element, Detectors)

    @prover
    def unfold(self, **defaults_config):
        '''
        From self = [s in Syndromes], deduce and return
        
            |- [s ⊆ Detectors]
        '''
        element = self.element

        from . import syndromes_membership_unfolding
        return syndromes_membership_unfolding.instantiate(
                {s:element})

    @prover
    def conclude(self, **defaults_config):
        '''
        From self = [s in Syndromes], and knowing or assuming that:
        
            [s ⊆ Detectors]

        deduce and return self.
        '''
        element = self.element

        if isinstance(element, CheckFunction):
            try:
                return element.deduce_in_syndromes()
            except Exception:
                pass

        from . import syndromes_membership_folding
        return syndromes_membership_folding.instantiate(
                {s:element})

    @relation_prover
    def deduce_in_bool(self, **defaults_config):
        '''
        Deduce and return that self = [s in Syndromes] is in Bool:

            |- [s in Syndromes] in Bool
        '''
        from . import syndromes_membership_is_bool
        return syndromes_membership_is_bool.instantiate(
                {s:self.element})


class DetectorsLiteral(Literal):
    '''
    DetectorsLiteral() (formatted as mathcal{D} in outputs) represents
    the set of all possible detectors.
    This might eventually need to be generalized to a function 
    parameterized with an operator type, etc.
    '''

    # the literal string for representing the set of Detectors
    def __init__(self, *, styles=None):
        Literal.__init__(
            self, string_format='Detectors', 
            latex_format=r'\mathcal{D}',
            styles=styles)


class ObservableSetsLiteral(Literal):
    '''
    ObservableSetsLiteral() (formatted as ObsSets_{l} in outputs)
    represents the set of all possible subsets of the set of applicable
    observables (detectors and the logical observable l).

    ObservableSets then consists of observable sets, each of which is
    given by:

        s = H(e),       if A_{l}(e) = 0
            H(e) U {l}, if A_{l}(e) = 1

    for some error e (itself a set of fault), check matrix (or check
    function) H, and action matrix (or action function) A_{l}.

    Elements of ObservableSets serve as nodes in the BUFILO-generating
    graph.

    '''

    # the literal string for representing the set of ObservableSets
    def __init__(self, *, styles=None):
        Literal.__init__(
            self, string_format='ObsSets', 
            latex_format=r'\textsc{ObsSets}_{\ell}',
            styles=styles)

    def membership_object(self, element):
        return ObservableSetsMembership(element, self)


class ObservableSetsMembership(SetMembership):
    '''
    Defines methods that apply to membership in the set of all
    ObservableSets.

    UNDER CONSTRUCTION
    '''

    def __init__(self, element, domain):
        SetMembership.__init__(self, element, domain)

    # def side_effects(self, judgment):
    #     '''
    #     TBA.
    #     '''
    #     yield self.unfold

    @equality_prover('defined', 'define')
    def definition(self, **defaults_config):
        '''
        From self = [s in ObservableSets], deduce and return
        
            [s in ObservableSets] = [s ⊆ Detectors U {l}]
        '''
        element = self.element

        from . import observable_sets_membership_def
        return observable_sets_membership_def.instantiate(
                {s:element})

    def as_defined(self):
        '''
        From self = [s in ObservableSets], construct and return the
        expression (NOT a Judgment):
        
            [s ⊆ Detectors U {l}]
        '''
        element = self.element

        from . import _ell, Detectors
        from proveit.logic.sets import SubsetEq, Union

        return SubsetEq(element, Union(Detectors, Set(_ell)))

    @prover
    def unfold(self, **defaults_config):
        '''
        From self = [s in ObservableSets], and knowing or assuming self
        to be True, deduce and return
        
            [s ⊆ Detectors U {l}]

        '''
        element = self.element

        from . import observable_sets_membership_unfolding
        return observable_sets_membership_unfolding.instantiate(
                {s:element})

    @prover
    def conclude(self, **defaults_config):
        '''
        From self = [s in ObservableSets], and knowing or assuming:

            [s ⊆ Detectors U {l}]

        to be True, deduce and return self.

        Also check some special cases: if s is an ObservableSet(e, l),
        for some error e, then by definition s will be in the set of
        ObservableSets. (That's what ObservableSet(e, l) means.)

        '''
        element = self.element
        domain  = self.domain

        # Check some special cases first

        # elem is an ObservableSet
        if isinstance(element, ObservableSet):
            from . import Errors
            if InSet(element.operands[0], Errors).proven():
                from . import obs_set_of_error_in_obs_sets
                _e_sub = element.operands[0]
                return obs_set_of_error_in_obs_sets.instantiate({e:_e_sub})

            from . import Faults

            if (isinstance(element.operands[0], Set)
                and element.operands[0].operands.is_single()
                and InSet(element.operands[0].operands[0], Faults).readily_provable()):
                from . import obs_set_of_fault_in_obs_sets
                _f_sub = element.operands[0].operands[0]
                return obs_set_of_fault_in_obs_sets.instantiate({f:_f_sub})

        # elem is a syndrome output from CheckFunction
        if isinstance(element, CheckFunction):
            from . import Errors
            if InSet(element.operand, Errors).proven():
                from . import error_syndrome_in_obs_sets
                _e_sub = element.operand
                return error_syndrome_in_obs_sets.instantiate({e:_e_sub})

            from . import Faults

            if (isinstance(element.operand, Set)
                and element.operand.operands.is_single()
                and InSet(element.operand.operands[0], Faults).readily_provable()):
                from . import fault_syndrome_in_obs_sets
                _f_sub = element.operand.operands[0]
                return fault_syndrome_in_obs_sets.instantiate({f:_f_sub})


        from . import observable_sets_membership_folding
        return observable_sets_membership_folding.instantiate(
                {s:element})


class ObservableSet(Function):
    '''
    ObservableSet(e, l), appearing as Obs_{l}(e) in outputs, represents
    the set of observables associated with error e, given by:

        Obs_{l}(e) = [H(e)       if A_{l}(e) = 0],
                     [H(e) U {l} if A_{l}(e) = 1]
    '''

    # Literal operator for the ObservableSet function,
    # but see further below for actual string and latex forms.
    _operator_ = Literal(
            string_format='Obs_{l}',
            latex_format=r'\textsc{Obs}_{\ell}',
            theory=__file__)

    def __init__(self, e, l, *, styles=None):
        '''
        Create/represent ObservableSet(e, l), the set of observables
        associated with error e with respect to logical operator l.
        '''
        super().__init__(
                self._operator_, (e, l), styles=styles)

    def string(self, **kwargs):
        return ('Obs_{' + self.operands[1].string()
                + '}(' + self.operands[0].string() + ')')

    def latex(self, **kwargs):
        return (r'\textsc{Obs}_{' + self.operands[1].latex()
                + r'}(' + self.operands[0].latex() + r')')

    
    @equality_prover('defined', 'define')
    def definition(self, **defaults_config):
        '''
        From self = [ObservableSet(e, l)], deduce and return
        
            [ObservableSet(e, l)] = H(e) U {l | A_{l}(e) = 1}

        '''
        _e_sub = self.operands[0]
        _l_sub = self.operands[1]

        from . import observable_set_def
        return observable_set_def.instantiate({l:_l_sub, e:_e_sub})


class BufiloGeneratingGraphLiteral(Literal):
    '''
    BufiloGeneratingGraphLiteral() (formatted as G_{l,v}^{BUF} in
    outputs), for logical operator l and choice function v,
    represents the BUFILO-generating graph G = (V, E), where the
    set V of vertices is the set ObsSets_{l} of all possible
    observable sets, and the set E of (directed) edges is
    the set of all ordered pairs (s, s'), where:

      * s, s' in ObsSets_{l};
      * v(s) ∈ (s - s')

    BufiloGeneratingGraph is then defined in the QEC2 common
    notebook as

        BufiloGeneratingGraph = BufiloGeneratingGraphLiteral().
    '''

    # the literal string for representing the BufiloGeneratingGraphLiteral
    def __init__(self, *, styles=None):
        Literal.__init__(
            self, string_format='G_{l v}', 
            latex_format=r'G_{\ell \nu}^{\textsc{buf}}',
            styles=styles)

    @equality_prover('defined', 'define')
    def definition(self, **defaults_config):
        '''
        From self = [BufiloGeneratingGraph], deduce and return
        
            [BufiloGeneratingGraph] = Graph(V, E),

        where:

            V = ObservableSets;
            E = {(s, s') | s,s' ∈ ObservableSets ⋀ v(s) = (s - s')}

        '''
        from . import buf_gen_graph_def
        return buf_gen_graph_def


class CheckFunction(Function):
    '''
    CheckFunction(e) is a function version of the 'check matrix',
    taking an error e as input (and recall that an error e is just
    a set of faults) and producing/representing a syndrome output
    (i.e., a set of checks or detectors)
    '''

    # operator for the CheckFunction function.
    _operator_ = Literal(
            string_format='H',
            latex_format=r'H\!',
            theory=__file__)

    def __init__(self, e, *, styles=None):
        '''
        Create CheckFunction(e), as H(e), the syndrome associated
        with error e.
        '''
        super().__init__(
                CheckFunction._operator_, e, styles=styles)

    @relation_prover
    def deduce_in_syndromes(self, **defaults_config):
        '''
        Deduce that this CheckFunction(e) operation is an element
        of the set of Syndromes.
        '''
        from . import check_fxn_of_e_is_syndrome
        _e_sub = self.operand
        return check_fxn_of_e_is_syndrome.instantiate({e:_e_sub})


class ActionFunction(Function):
    '''
    ActionFunction(l, e) is a function version of the 'action matrix',
    taking a logical operator l and error e as input (and recall that
    an error e is just a set of faults) and producing/representing 
    the logical action (relative to the logical operator l), which
    should be 0 (no action) or 1 (logical l applied).
    '''

    # operator for the ActionFunction function.
    _operator_ = Literal(
            string_format='A',
            latex_format=r'A',
            theory=__file__)

    def __init__(self, l, e, *, styles=None):
        '''
        Create ActionFunction(e), as A_{l}(e), the logical action
        l resulting from error e.
        '''
        super().__init__(
                ActionFunction._operator_, (l, e), styles=styles)

    def string(self, **kwargs):
        return ('A_{' + self.operands[0].string()
                + '}(' + self.operands[1].string() + ')')

    def latex(self, **kwargs):
        return (r'A_{' + self.operands[0].latex()
                + r'}(' + self.operands[1].latex() + r')')

    @relation_prover
    def deduce_in_bit_set(self, **defaults_config):
        '''
        Deduce that this ActionFunction(e) operation is an element
        of the two-element bit set {0, 1}.
        '''
        from . import action_fxn_of_e_is_0_or_1
        _e_sub = self.operands[1]
        return action_fxn_of_e_is_0_or_1.instantiate({e:_e_sub})


class EdgeFaults(Function):
    '''
    EdgeFaults(s, s', G), equivalently EdgeFaults((s, s'), G),
    represents the set of faults each of which takes the observable
    set s to the observable set s' (Definition 2 of the HERD paper):

      [f in EdgeFaults(s, s', G)] =
      [f in FAULTS  AND  s' = s ∆ Obs_{l}({f})]

    where:

      Obs_{l} is the ObservableSet function, Obs_{l}(e) = H(e) U
          {l | A_{l}(e) = 1}, with H the CheckFunction and A_{l}
          the ActionFunction;
      ∆ denotes the set-theoretic symmetric difference.

    See the edge_faults_membership_def axiom. The graph G does not
    affect the membership condition; it only determines which pairs
    (s, s') are edges.
    '''

    # The literal operator for the EdgeFaults function.
    _operator_ = Literal(
            string_format='EdgeFaults',
            latex_format=r'\textrm{EdgeFaults}',
            theory=__file__)

    def __init__(self, *operands, styles=None):
        '''
        Create/represent EdgeFaults(e) or EdgeFaults(s, t), the set
        of faults each of which takes state s to state t (via edge e,
        which then implicitly determines state s and state t).
        '''
        if len(operands) == 2:
            # the operands consist of an edge e and a graph G
            self.edge = operands[0]
            self.graph = operands[1]
        elif len(operands) == 3:
            # the operands consist of two nodes s, t (defining an edge),
            # followed by a graph G
            from proveit import ExprTuple
            self.edge = ExprTuple(operands[0], operands[1])
            self.graph = operands[2]
        else:
            # wrong number of operands supplied
            raise ValueError(
                f"Usage: EdgeFaults(e, G) or EdgeFaults(s, t, G), "
                f"using two or three operands, where the operands consist "
                f"of either: (1) a single edge 'e' and a graph 'G' "
                f"containing the supplied edge, OR (2) two adjacent nodes "
                f"'s' and 't' and the graph 'G' containing those nodes. "
                f"Instead, the supplied operands were: {operands}.")

        super().__init__(
                self._operator_, (self.edge, self.graph), styles=styles)

    def string(self, **kwargs):
        return ('F_{edge, ' + self.graph.string()
                + '}(' + self.edge.string() + ')')

    def latex(self, **kwargs):
        from proveit import ExprTuple
        if not isinstance(self.edge, ExprTuple):
            return (r'\mathcal{F}_{' + self.graph.latex()
                    + r'}^{\text{edge}}(' + self.edge.latex() + r')')
        return (r'\mathcal{F}_{' + self.graph.latex()
                    + r'}^{\text{edge}}('
                    + self.edge[0].latex() + ', '
                    + self.edge[1].latex() + r')')

    def membership_object(self, element):
        from . import EdgeFaultsMembership
        return EdgeFaultsMembership(element, self)


class EdgeFaultsMembership(SetMembership):
    '''
    Defines methods that apply to membership in the set
    EdgeFaults(e, G) or EdgeFaults(s, s', G), the set of faults
    each of which takes observable set s to observable set s'
    (along edge e = (s, s')). See the edge_faults_membership_def
    axiom:

      [f in EdgeFaults(s, s', G)] =
      [f in FAULTS  AND  s' = s ∆ Obs_{l}({f})]

    These methods require the edge to be given explicitly as a
    pair (s, s') of end-nodes.
    '''

    def __init__(self, element, domain):
        SetMembership.__init__(self, element, domain)

    def _explicit_edge_ends(self, method_name):
        from proveit import ExprTuple
        edge = self.domain.edge
        if not isinstance(edge, ExprTuple) or edge.num_entries() != 2:
            raise NotImplementedError(
                f"EdgeFaultsMembership.{method_name}() is implemented "
                f"only for cases where the edge has explicit end-nodes "
                f"specified, which is not the case for the supplied "
                f"edge: {edge}.")
        return edge[0], edge[1]

    @equality_prover('defined', 'define')
    def definition(self, **defaults_config):
        '''
        From self = [f in EdgeFaults(s, s', G)], deduce and return the
        equality

          [f in EdgeFaults(s, s', G)] =
          [f in FAULTS  AND  s' = s ∆ Obs_{l}({f})]

        (requires s, s' in ObsSets and IsGraph(G)).
        '''
        from . import edge_faults_membership_def, s_prime
        _s_sub, _s_prime_sub = self._explicit_edge_ends('definition')
        return edge_faults_membership_def.instantiate(
                {G:self.domain.graph, s:_s_sub, s_prime:_s_prime_sub,
                 f:self.element},
                auto_simplify=False)

    def as_defined(self):
        '''
        From self = [f in EdgeFaults(s, s', G)], return the expression
        (NOT a judgment):

          [f in FAULTS  AND  s' = s ∆ Obs_{l}({f})]
        '''
        from proveit.logic.sets import SymmetricDifference
        from . import _ell, Faults, ObservableSet
        _s, _s_prime = self._explicit_edge_ends('as_defined')
        return And(InSet(self.element, Faults),
                   Equals(_s_prime,
                          SymmetricDifference(
                              _s, ObservableSet(Set(self.element), _ell))))

    @prover
    def unfold(self, **defaults_config):
        '''
        From self = [f in EdgeFaults(s, s', G)], deduce and return

          [f in FAULTS  AND  s' = s ∆ Obs_{l}({f})]

        (requires s, s' in ObsSets and IsGraph(G)).
        '''
        from . import edge_faults_membership_unfolding, s_prime
        _s_sub, _s_prime_sub = self._explicit_edge_ends('unfold')
        return edge_faults_membership_unfolding.instantiate(
            {G:self.domain.graph, f:self.element, s:_s_sub,
             s_prime:_s_prime_sub},
            auto_simplify=False)

    @prover
    def conclude(self, **defaults_config):
        '''
        Derive self = [f in EdgeFaults(s, s', G)] from f in FAULTS and
        s' = s ∆ Obs_{l}({f}) (with s, s' in ObsSets and IsGraph(G)).
        '''
        from . import edge_faults_membership_folding, s_prime
        _s_sub, _s_prime_sub = self._explicit_edge_ends('conclude')
        return edge_faults_membership_folding.instantiate(
            {G:self.domain.graph, f:self.element, s:_s_sub,
             s_prime:_s_prime_sub})


class RealizationSets(Function):
    '''
    RealizationSets(E, G), for some sequence E = (e1, e2, ..., en) of
    edges e1, e2, ..., en in graph G, is the
    set of fault sets of the form {f1, f2, ..., fn}, each of
    which corresponds to the set {e1, e2, ..., en} of edges,
    in the sense that fault f_{i} takes observable set s_{i-1} to s_{i}
    along edge e_{i}.
    This is somewhat difficult to describe. An element of
    RealizationSets(E, G) is a set of faults that correspond to
    "traveling" along the sequence of edges (although the edges here
    are not required to form an actual path in graph G). As implied,
    there might be more than one such fault set that corresponds
    to the same sequence of edges in G.
    '''

    # The literal operator for the RealizationSets function.
    _operator_ = Literal(
            string_format='RealizationSets',
            latex_format=r'\textrm{RealizationSets}',
            theory=__file__)

    def __init__(self, E, G, *, styles=None):
        '''
        Create/represent RealizationSets(E, G), the set of fault
        sets each set corresponding to the edge sequence
        E = (e1,...,en) in graph G.
        '''
        self.graph = G
        self.edges = E
        super().__init__(
                self._operator_, (E, G), styles=styles)

    def string(self, **kwargs):
        return ('RealizationSets{' + self.graph.string()
                + '}(' + self.edges.string() + ')')

    def latex(self, **kwargs):
        from proveit import ExprTuple
        return (r'\textrm{RealizationSets}_{' + self.graph.latex()
                    + r'}('
                    + self.edges.latex() + r')')

    def membership_object(self, element):
        from . import RealizationSetsMembership
        return RealizationSetsMembership(element, self)


class RealizationSetsMembership(SetMembership):
    '''
    Defines methods that apply to membership in the set
    RealizationSets(E, G), the set of fault sets corresponding
    to the edge sequence E = (e1, e1, ..., en) in graph G.

    UNDER CONSTRUCTION. 
    '''

    def __init__(self, element, domain):
        SetMembership.__init__(self, element, domain)
