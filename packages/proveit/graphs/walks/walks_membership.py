from typing import Literal as TypeLiteral
from proveit import (a, b, i, k, l, u, v, C, G, P, S, T, W,
        equality_prover, Function, NamedExprs, prover, relation_prover)
from proveit.logic import (And, Equals, Forall, InSet, SetMembership,
            SetNonmembership)
from proveit.logic.sets import (
        AllDistinct, Functions, Injections, Restriction, SetOfAll)
from proveit.numbers import zero, one, Add, Interval, subtract
from proveit.graphs import (AdjacentVertices, BeginningVertex,
            Circuits, ClosedWalks, Edges, EdgeSequence, EndingVertex,
            Graph, Paths, Size, Vertices, Walks)


class WalksOfMembership(SetMembership):
    '''
    Defines methods that apply to membership in the set
    of (possibly a-b) walks in the simple finite graph G, denoted
    WalksOf(G), WalksOf(G, a -> ), WalksOf(G, -> b), or
    WalksOf(G, a -> b).
    See related membership classes further below for Trails and Paths.
    '''

    def __init__(self, element, domain):
        SetMembership.__init__(self, element, domain)

    @equality_prover('defined', 'define')
    def definition(self, **defaults_config):
        '''
        From self = [W in WalksOf(G)], deduce and return the equality:
        
            [W in Walks(G)]
            = W in the Union of all n-tuples of (v1, ..., vn) such that:
              (1) v1,...,vn in Vertices(G), and
              (2) Every pair v_{i}, v_{i+1} of vertices are adjacent in
                  graph G (for i in {1, 2, ..., n-1}).

        From self = [W in WalksOf(G, begin=a, end=b)], deduce and
        return the equality above with the additional constraints that:

              (3) v1 = a
              (4) vn = b

        Similarly adjusted for cases where just 'begin' or just 'end'
        is specified.
        '''

        _W_sub = self.element
        _G_sub = self.domain.graph

        _has_begin = hasattr(self.domain, 'begin')
        _has_end   = hasattr(self.domain, 'end')

        if (_has_begin and _has_end):
            from . import walks_of_graph_with_ends_membership_def
            _a_sub = self.domain.begin
            _b_sub = self.domain.end
            return walks_of_graph_with_ends_membership_def.instantiate(
                    {G:_G_sub, W:_W_sub, a:_a_sub, b:_b_sub},
                    auto_simplify=False)

        if _has_begin:
            from . import walks_of_graph_with_begin_membership_def
            _a_sub = self.domain.begin
            return walks_of_graph_with_begin_membership_def.instantiate(
                    {G:_G_sub, W:_W_sub, a:_a_sub}, auto_simplify=False)

        if _has_end:
            from . import walks_of_graph_with_end_membership_def
            _b_sub = self.domain.end
            return walks_of_graph_with_end_membership_def.instantiate(
                    {G:_G_sub, W:_W_sub, b:_b_sub}, auto_simplify=False)

        from . import walks_of_graph_membership_def
        return walks_of_graph_membership_def.instantiate(
                    {G:_G_sub, W:_W_sub}, auto_simplify=False)

    @equality_prover('existential_defined', 'existential_define')
    def existential_definition(
                self, idx: TypeLiteral[0,1] = 1, **defaults_config):
        '''
        From self = [W in WalksOf(G)], deduce and return the equality:
        
            [W in Walks(G)]
            = There exists NaturalPos n and v1,...,vn in Vertices(G)
              such that::
              (1) W = (v1,...,vn), and
              (2) Every pair v_{i}, v_{i+1} of vertices are adjacent in
                  graph G (for i in {1, 2, ..., n-1}).

        From self = [W in WalksOf(G, begin=a, end=b)], deduce and return
        the equality above with the additional "such that" constraints:

              (3) v1 = a
              (4) vn = b

        Similarly adjusted for cases where just 'begin' or just 'end'
        is specified.

        If idx = 0 is specified, the vertices are indexed from
        0 to n instead of from 1 to n (but only for the "begin"
        case right now).
        '''

        _W_sub = self.element
        _G_sub = self.domain.graph

        _has_begin  = hasattr(self.domain, 'begin')
        _has_end    = hasattr(self.domain, 'end')
        _has_length = hasattr(self.domain, 'length')

        if (_has_begin and _has_end):
            from . import walks_of_graph_membership_with_ends_exists_def
            _a_sub = self.domain.begin
            _b_sub = self.domain.end
            return walks_of_graph_membership_with_ends_exists_def.instantiate(
                    {G:_G_sub, W:_W_sub, a:_a_sub, b:_b_sub},
                    auto_simplify=False)

        if (_has_begin and _has_length):
            _a_sub = self.domain.begin
            _l_sub = self.domain.length
            if idx == 1:
                from . import (
                    walks_of_graph_membership_with_begin_and_len_exists_def)
                return (
                    walks_of_graph_membership_with_begin_and_len_exists_def.
                    instantiate(
                        {G:_G_sub, W:_W_sub, a:_a_sub, l:_l_sub},
                        auto_simplify=False))

            elif idx == 0:
                from . import (
                    walks_of_membership_with_begin_and_len_exists_def_idx_0)
                return (
                    walks_of_membership_with_begin_and_len_exists_def_idx_0.
                    instantiate(
                        {G:_G_sub, W:_W_sub, a:_a_sub, l:_l_sub},
                        auto_simplify=False))

            else:
                raise ValueError(
                    "In calling WalksOfMembership.existential_definition(), "
                    f"idx = {idx} instead of 0 or 1.")

        if _has_begin:
            if idx == 1:
                from . import walks_of_graph_membership_with_begin_exists_def
                _a_sub = self.domain.begin
                return walks_of_graph_membership_with_begin_exists_def.instantiate(
                        {G:_G_sub, W:_W_sub, a:_a_sub}, auto_simplify=False)

            elif idx == 0:
                from . import walks_of_membership_with_begin_exists_def_idx_0
                _a_sub = self.domain.begin
                return (walks_of_membership_with_begin_exists_def_idx_0.
                       instantiate(
                        {G:_G_sub, W:_W_sub, a:_a_sub}, auto_simplify=False))

            else:
                raise ValueError(
                    "In calling WalksOfMembership.existential_definition(), "
                    f"idx = {idx} instead of 0 or 1.")

        if _has_end:
            from . import walks_of_graph_membership_with_end_exists_def
            _b_sub = self.domain.end
            return walks_of_graph_membership_with_end_exists_def.instantiate(
                    {G:_G_sub, W:_W_sub, b:_b_sub}, auto_simplify=False)

        from . import walks_of_graph_membership_exists_def
        return walks_of_graph_membership_exists_def.instantiate(
                    {G:_G_sub, W:_W_sub}, auto_simplify=False)

    @prover
    def unfold(self, **defaults_config):
        '''
        From self = [W in WalksOf(G)], and knowing or assuming self,
        derive and return the claim that:

            W in the Union of all n-tuples of (v1, ..., vn) such that:
            (1) v1,...,vn in Vertices(G), and
            (2) Every pair v_{i}, v_{i+1} of vertices are adjacent in
                  graph G (for i in {1, 2, ..., n-1}).
        
        From self = [W in WalksOf(G, ends=(a,b))], and knowing or
        assuming self, deduce and return the claim above along with
        the additional conclusions that:

              (3) v1 = a
              (4) vn = b

        Similarly adjusted for cases where just 'begin' or just 'end'
        is specified.
        '''

        _W_sub = self.element
        _G_sub = self.domain.graph

        _has_begin = hasattr(self.domain, 'begin')
        _has_end   = hasattr(self.domain, 'end')

        if (_has_begin and _has_end):
            from . import walks_of_graph_with_ends_membership_unfolding
            _a_sub = self.domain.begin
            _b_sub = self.domain.end
            return walks_of_graph_with_ends_membership_unfolding.instantiate(
                    {G:_G_sub, W:_W_sub, a:_a_sub, b:_b_sub},
                    auto_simplify=False)

        if _has_begin:
            from . import walks_of_graph_with_begin_membership_unfolding
            _a_sub = self.domain.begin
            return walks_of_graph_with_begin_membership_unfolding.instantiate(
                    {G:_G_sub, W:_W_sub, a:_a_sub}, auto_simplify=False)

        if _has_end:
            from . import walks_of_graph_with_end_membership_unfolding
            _b_sub = self.domain.end
            return walks_of_graph_with_end_membership_unfolding.instantiate(
                    {G:_G_sub, W:_W_sub, b:_b_sub}, auto_simplify=False)

        from . import walks_of_graph_membership_unfolding
        return walks_of_graph_membership_unfolding.instantiate(
                    {G:_G_sub, W:_W_sub}, auto_simplify=False)

    @prover
    def existential_unfold(self, idx: TypeLiteral[0,1] = 1, **defaults_config):
        '''
        From self = [W in WalksOf(G)], and knowing or assuming self,
        derive and return the claim that:

            There exists NaturalPos n and v1,...,vn in Vertices(G)
            such that:
            (1) W = (v1,...,vn), and
            (2) Every pair v_{i}, v_{i+1} of vertices are adjacent in
                graph G (for i in {1, 2, ..., n-1}).
        
        From self = [W in WalksOf(G, begin=a, end=b)], and knowing or
        assuming self, deduce and return the claim above along with
        the additional conclusions that:

            (3) v1 = a
            (4) vn = b

        Similarly adjusted for cases where just 'begin' or just 'end'
        is specified.

        If idx = 0 is specified, the vertices are indexed from
        0 to n instead of from 1 to n (but only for the "begin"
        case right now).
        '''

        _W_sub = self.element
        _G_sub = self.domain.graph

        _has_begin  = hasattr(self.domain, 'begin')
        _has_end    = hasattr(self.domain, 'end')
        _has_length = hasattr(self.domain, 'length')

        if (_has_begin and _has_end):
            from . import walks_of_graph_membership_with_ends_exists_unfolding
            _a_sub = self.domain.begin
            _b_sub = self.domain.end
            return walks_of_graph_membership_with_ends_exists_unfolding.instantiate(
                    {G:_G_sub, W:_W_sub, a:_a_sub, b:_b_sub},
                    auto_simplify=False)

        if (_has_begin and _has_length):
            _a_sub = self.domain.begin
            _l_sub = self.domain.length
            if idx == 1:
                from . import (
                    walks_of_graph_membership_with_begin_and_len_exists_unfolding)
                return (
                    walks_of_graph_membership_with_begin_and_len_exists_unfolding.
                    instantiate(
                        {G:_G_sub, W:_W_sub, a:_a_sub, l:_l_sub},
                        auto_simplify=False))

            elif idx == 0:
                from . import (
                    walks_of_membership_with_begin_and_len_exists_unfolding_idx_0)
                return (
                    walks_of_membership_with_begin_and_len_exists_unfolding_idx_0.
                    instantiate(
                        {G:_G_sub, W:_W_sub, a:_a_sub, l:_l_sub},
                        auto_simplify=False))

            else:
                raise ValueError(
                    "In calling WalksOfMembership.existential_definition(), "
                    f"idx = {idx} instead of 0 or 1.")

        if _has_begin:
            if idx == 1:
                from . import walks_of_graph_membership_with_begin_exists_unfolding
                _a_sub = self.domain.begin
                return walks_of_graph_membership_with_begin_exists_unfolding.instantiate(
                    {G:_G_sub, W:_W_sub, a:_a_sub}, auto_simplify=False)
            elif idx == 0:
                from . import (
                    walks_of_membership_with_begin_exists_unfolding_idx_0)
                _a_sub = self.domain.begin
                return (walks_of_membership_with_begin_exists_unfolding_idx_0.
                    instantiate(
                    {G:_G_sub, W:_W_sub, a:_a_sub}, auto_simplify=False))

        if _has_end:
            from . import walks_of_graph_membership_with_end_exists_unfolding
            _b_sub = self.domain.end
            return walks_of_graph_membership_with_end_exists_unfolding.instantiate(
                    {G:_G_sub, W:_W_sub, b:_b_sub}, auto_simplify=False)

        from . import walks_of_graph_membership_exists_unfolding
        return walks_of_graph_membership_exists_unfolding.instantiate(
                    {G:_G_sub, W:_W_sub}, auto_simplify=False)

    @prover
    def conclude(self, **defaults_config):
        '''
        Called on self = [W in WalksOf(G)], and
        knowing or assuming that W is in the Union of all n-tuples
        (v1, ..., vn) such that:

            (1) v1,...,vn in Vertices(G), and
            (2) Every pair v_{i}, v_{i+1} of vertices are adjacent in
                  graph G (for i in {1, 2, ..., n-1}),

        derive and return self.

        Called on self = [W in WalksOf(G, ends=(a,b))], and
        knowing or assuming the information specified above for
        WalksOf(G) plus knowing or assuming the additional info that:

            (3) v1 = a
            (4) vn = b

        derive and return self.

        Similarly adjusted for cases where just 'begin' or just 'end'
        is specified.

        Called on self = [(v) in WalksOf(G)], and knowing or assuming
        that v in Vertices(G), derive and return self.
        '''

        from proveit import ExprTuple

        _W_sub = self.element
        _G_sub = self.domain.graph

        _single_vertex = (isinstance(_W_sub, ExprTuple)
                          and _W_sub.is_single())
        _has_begin = hasattr(self.domain, 'begin')
        _has_end   = hasattr(self.domain, 'end')

        if (_has_begin and _has_end):
            if _single_vertex:
                from . import vertex_is_walk_with_ends
                _v_sub = _W_sub[0]
                return vertex_is_walk_with_ends.instantiate(
                    {G:_G_sub, v:_v_sub})
            from . import walks_of_graph_with_ends_membership_folding
            _a_sub = self.domain.begin
            _b_sub = self.domain.end
            return walks_of_graph_with_ends_membership_folding.instantiate(
                    {G:_G_sub, W:_W_sub, a:_a_sub, b:_b_sub},
                    auto_simplify=False)

        if _has_begin:
            if _single_vertex:
                from . import vertex_is_walk_with_begin
                _v_sub = _W_sub[0]
                return vertex_is_walk_with_begin.instantiate(
                    {G:_G_sub, v:_v_sub})
            from . import walks_of_graph_with_begin_membership_folding
            _a_sub = self.domain.begin
            return walks_of_graph_with_begin_membership_folding.instantiate(
                    {G:_G_sub, W:_W_sub, a:_a_sub}, auto_simplify=False)

        if _has_end:
            if _single_vertex:
                from . import vertex_is_walk_with_end
                _v_sub = _W_sub[0]
                return vertex_is_walk_with_end.instantiate(
                    {G:_G_sub, v:_v_sub})
            from . import walks_of_graph_with_end_membership_folding
            _b_sub = self.domain.end
            return walks_of_graph_with_end_membership_folding.instantiate(
                    {G:_G_sub, W:_W_sub, b:_b_sub}, auto_simplify=False)

        # neither end specified
        if _single_vertex:
                from . import vertex_is_walk
                _v_sub = _W_sub[0]
                return vertex_is_walk.instantiate(
                    {G:_G_sub, v:_v_sub})
        from . import walks_of_graph_membership_folding
        return walks_of_graph_membership_folding.instantiate(
                    {G:_G_sub, W:_W_sub}, auto_simplify=False)

    @prover
    def existential_conclude(self, **defaults_config):
        '''
        Called on self = [W in WalksOf(G)], and knowing or assuming
        that:

            There exists NaturalPos n and v1,...,vn in Vertices(G)
            such that:
            (1) W = (v1,...,vn), and
            (2) Every pair v_{i}, v_{i+1} of vertices are adjacent in
                graph G (for i in {1, 2, ..., n-1}).
        
        derive and return self.

        Called on self = [W in WalksOf(G, begin=a, end=b)], and
        knowing or assuming the information specified above for
        WalksOf(G) plus knowing or assuming the additional info that:

            (3) v1 = a
            (4) vn = b

        derive and return self.

        Similarly adjusted for cases where just 'begin' or just 'end'
        is specified.
        '''

        _W_sub = self.element
        _G_sub = self.domain.graph

        _has_begin = hasattr(self.domain, 'begin')
        _has_end   = hasattr(self.domain, 'end')

        if (_has_begin and _has_end):
            from . import walks_of_graph_membership_with_ends_exists_folding
            _a_sub = self.domain.begin
            _b_sub = self.domain.end
            return (
                walks_of_graph_membership_with_ends_exists_folding.
                instantiate(
                    {G:_G_sub, W:_W_sub, a:_a_sub, b:_b_sub},
                    auto_simplify=False)
            )

        if _has_begin:
            from . import walks_of_graph_membership_with_begin_exists_folding
            _a_sub = self.domain.begin
            return (
                walks_of_graph_membership_with_begin_exists_folding.
                instantiate(
                    {G:_G_sub, W:_W_sub, a:_a_sub}, auto_simplify=False)
            )

        if _has_end:
            from . import walks_of_graph_membership_with_end_exists_folding
            _b_sub = self.domain.end
            return (
                walks_of_graph_membership_with_end_exists_folding.
                instantiate(
                    {G:_G_sub, W:_W_sub, b:_b_sub}, auto_simplify=False)
            )

        from . import walks_of_graph_membership_exists_folding
        return walks_of_graph_membership_exists_folding.instantiate(
                    {G:_G_sub, W:_W_sub}, auto_simplify=False)

        # OLD #

        # if hasattr(self.domain, 'ends'):
        #     _a_sub = self.domain.ends[0]
        #     _b_sub = self.domain.ends[1]
        #     from . import walks_of_graph_membership_with_ends_exists_folding
        #     return walks_of_graph_membership_with_ends_exists_folding.instantiate(
        #             {G:_G_sub, W:_W_sub, a:_a_sub, b:_b_sub},
        #             auto_simplify=False)

        # from . import walks_of_graph_membership_exists_folding
        # return walks_of_graph_membership_exists_folding.instantiate(
        #             {G:_G_sub, W:_W_sub}, auto_simplify=False)


class WalksMembership(SetMembership):
    '''
    Defines methods that apply to membership in the set
    of length-k walks in the simple graph G, denoted Walks(k, G).
    See related membership classes further below for Trails and Paths.
    '''

    def __init__(self, element, domain):
        SetMembership.__init__(self, element, domain)

    def side_effects(self, judgment):
        '''
        Yield side-effects when proving 'W in Walks(k, G)' for
        k in Natural and G in Graphs.
        '''
        yield self.element_length_derivation

    @equality_prover('defined', 'define')
    def definition(self, **defaults_config):
        '''
        From self = [elem in Walks(k, G)], deduce and return:
        [elem in Walks(G)]
        = elem in {S | Adjacent(S(i), S(i+1))}
        for {S in Functions([0,...,k], Vertices(G))}
        '''
        from . import walks_membership_def
        element = self.element
        _G_sub  = self.domain.graph
        _k_sub  = self.domain.length
        return walks_membership_def.instantiate(
                {G: _G_sub, k: _k_sub, W: element },auto_simplify=False)

    def as_defined(self):
        '''
        From self = [elem in Walks(k, G)],
        return the expression (NOT a judgment):
        elem in {S | Adjacent(S(i), S(i+1))}
        for {S in Functions([0,...,k], Vertices(G))}
        '''
        element = self.element
        _G      = self.domain.graph
        _k      = self.domain.length
        return InSet(element,
               SetOfAll(S, S,
               conditions = [
                   Forall(i,
                   AdjacentVertices(
                           Function(S, i), Function(S, Add(i, one)), _G),
                   domain = Interval(zero, subtract(_k, one)))],
               domain = Functions(Interval(zero, _k), Vertices(_G))))

    @prover
    def unfold(self, **defaults_config):
        '''
        From self = [elem in Walks(k, G)], and knowing self,
        derive and return:
        elem in {S | Adjacent(S(i), S(i+1))}
        for {S in Functions([0,...,k], Vertices(G))}.
        '''
        from . import walks_membership_unfolding
        element = self.element
        _G_sub  = self.domain.graph
        _k_sub  = self.domain.length
        return walks_membership_unfolding.instantiate(
            {G: _G_sub, k: _k_sub, W: element}, auto_simplify=False)

    @prover
    def conclude(self, **defaults_config):
        '''
        Called on self = [W in Walks(k, G)], derive and return
        self, knowing or assuming at least one of the following:
        (1) W in Functions([0,...,k], Vertices(G)) AND
            forall i in [0,..., k-1][AdjacentVertices(W(i), W(i+1), G)]
        (2) elem in {S | Adjacent(S(i), S(i+1))}
            for {S in Functions([0,...,k], Vertices(G))}
        '''
        _W = self.element
        _G  = self.domain.graph
        _k  = self.domain.length
        functions_set = Functions(Interval(zero, _k), Vertices(_G))
        adj_verts = Forall(
            i, AdjacentVertices(Function(_W, i),
                                Function(_W, Add(i, one)), _G),
            domain = Interval(zero, subtract(_k, one)))
        if (InSet(_W, functions_set).proven()
            and adj_verts.proven()):
            from . import walks_membership_folding_components
            return walks_membership_folding_components.instantiate(
                    {G: _G, k: _k, W: _W},
                    auto_simplify=False)
        
        from . import walks_membership_folding
        return walks_membership_folding.instantiate(
            {G: _G, k: _k, W: _W}, auto_simplify=False)

    @relation_prover
    def deduce_in_bool(self, **defaults_config):
        from . import walks_membership_is_bool
        _G_sub = self.domain.graph
        _k_sub = self.domain.length
        _W_sub = self.element
        return walks_membership_is_bool.instantiate(
            {G:_G_sub, k:_k_sub, W:_W_sub}, auto_simplify=False)

    @prover
    def element_length_derivation(self, **defaults_config):
        '''
        Can't seem to make this work as an @equality_prover?
        From self = (element in Walks(k, G)) derive and return that
        WalkLength(element) = k.
        '''
        from . import walk_length_from_membership
        _G_sub = self.domain.graph
        _k_sub = self.domain.length
        _W_sub = self.element
        return walk_length_from_membership.instantiate(
                {G: _G_sub, k: _k_sub, W: _W_sub}, auto_simplify=False)


class ClosedWalksMembership(SetMembership):
    '''
    Defines methods that apply to membership in the set
    of length-k closed walks in the simple graph G, denoted
    ClosedWalks(k, G).
    '''

    def __init__(self, element, domain):
        SetMembership.__init__(self, element, domain)

    def side_effects(self, judgment):
        '''
        Yield side-effects when proving 'W in ClosedWalks(k, G)' for
        k in Natural and G in Graphs.
        '''
        yield self.derive_element_in_walks

    @equality_prover('defined', 'define')
    def definition(self, **defaults_config):
        '''
        From self = [elem in ClosedWalks(k, G)], deduce and return
        the equality:
            [elem in ClosedWalks(k, G)]
             = elem in {S | BeginningVertex(S) = EndingVertex(S)}
             for {S in Walks(k, G)}
        '''
        from . import closed_walks_membership_def
        element = self.element
        _G_sub  = self.domain.graph
        _k_sub  = self.domain.length
        return closed_walks_membership_def.instantiate(
                {G: _G_sub, k: _k_sub, W: element },auto_simplify=False)

    def as_defined(self):
        '''
        From self = [elem in ClosedWalks(k, G)],
        return the expression (NOT a judgment):
            elem in {S | BeginningVertex(S) = EndingVertex(S)}
            for {S in Walks(k, G)}
        '''
        element = self.element
        _G      = self.domain.graph
        _k      = self.domain.length
        return InSet(element,
               SetOfAll(S, S,
               conditions = [Equals(BeginningVertex(S), EndingVertex(S))],
               domain = Walks(_k, _G)))

    @prover
    def unfold(self, **defaults_config):
        '''
        From self = [elem in ClosedWalks(k, G)], and knowing (or
        (assuming) self, derive and return:
             elem in {S | BeginningVertex(S) = EndingVertex(S)}
             for {S in Walks(k, G)}.
        '''
        from . import closed_walks_membership_unfolding
        element = self.element
        _G_sub  = self.domain.graph
        _k_sub  = self.domain.length
        return closed_walks_membership_unfolding.instantiate(
            {G: _G_sub, k: _k_sub, W: element}, auto_simplify=False)

    @prover
    def conclude(self, **defaults_config):
        '''
        Called on self = [W in ClosedWalks(k, G)], derive and return
        self, knowing or assuming that:
            W in {S | BeginningVertex(S) = EndingVertex(S)}
            for {S in Walks(k, G)}
        '''
        _W = self.element
        _G  = self.domain.graph
        _k  = self.domain.length
        from . import closed_walks_membership_folding
        return closed_walks_membership_folding.instantiate(
            {G: _G, k: _k, W: _W}, auto_simplify=False)

    @relation_prover
    def deduce_in_bool(self, **defaults_config):
        from . import closed_walks_membership_is_bool
        _G_sub = self.domain.graph
        _k_sub = self.domain.length
        _W_sub = self.element
        return closed_walks_membership_is_bool.instantiate(
            {G:_G_sub, k:_k_sub, W:_W_sub}, auto_simplify=False)

    @prover
    def derive_element_in_walks(self, **defaults_config):
        from . import closed_walks_within_walks
        _G      = self.domain.graph
        _k      = self.domain.length
        return (closed_walks_within_walks.instantiate(
            {G:_G, k:_k}, auto_simplify=False)
            .derive_superset_membership(self.element, auto_simplify=False))


class TrailsMembership(SetMembership):
    '''
    Defines methods that apply to membership in the set
    of length-k trails in the simple graph G, denoted Trails(k, G).
    See related membership classes above and below for Walks and Paths.
    '''

    def __init__(self, element, domain):
        SetMembership.__init__(self, element, domain)

    def side_effects(self, judgment):
        '''
        Yield side-effects when proving 'W in Trails(k, G)' for
        k in Natural and G in Graphs.
        '''
        yield self.derive_element_in_walks

    @equality_prover('defined', 'define')
    def definition(self, **defaults_config):
        '''
        From self = [elem in Trails(k, G)], deduce and return:
        [elem in Trails(k, G)]
        = elem in
        {W | EdgeSequence(W) in Injections([0, ..., k-1], Edges(G))}
        for {W in Walks(k, G)}.
        W being in Walks(k, G) takes care of the requirement that 
        consecutive elements of the vertex sequence are adjacent in
        the graph G.
        '''
        from . import trails_membership_def
        element = self.element
        _G_sub  = self.domain.graph
        _k_sub  = self.domain.length
        return trails_membership_def.instantiate(
                {G: _G_sub, k: _k_sub, T: element },auto_simplify=False)

    def as_defined(self):
        '''
        From self = [elem in Trails(k, G)],
        return the expression (NOT a judgment):
        elem in {W | EdgeSequence(W) in
                 Injections([0, ..., k-1], Edges(G))}
        for {W in Walks(k, G)}
        '''
        element = self.element
        _G      = self.domain.graph
        _k      = self.domain.length
        return InSet(element,
               SetOfAll(W, W,
               conditions = [
                   InSet(EdgeSequence(W),
                   Injections(Interval(zero, subtract(_k, one)), Edges(_G)))],
               domain = Walks(_k, _G)))

    @prover
    def unfold(self, **defaults_config):
        '''
        From self = [elem in Trails(k, G)], and knowing or assuming
        self, derive and return:
        elem in {W | EdgeSequence(W) in
                 Injections([0, ..., k-1], Edges(G))}
                 for {W in Walks(k, G)}.
        '''
        from . import trails_membership_unfolding
        element = self.element
        _G_sub  = self.domain.graph
        _k_sub  = self.domain.length
        return trails_membership_unfolding.instantiate(
            {G: _G_sub, k: _k_sub, T: element}, auto_simplify=False)

    @prover
    def conclude(self, **defaults_config):
        '''
        Called on self = [W in Trails(k, G)], derive and return
        self, knowing or assuming at least one of the following:
        (1) W in Walks(k, G) AND
            EdgeSeq(W) in Injections([0,...,k-1], Edges(G))
        (2) W in {W | EdgeSequence(W) in
                 Injections([0, ..., k-1], Edges(G))}
                 for {W in Walks(k, G)}
        '''
        _W = self.element
        _G  = self.domain.graph
        _k  = self.domain.length
        injections_set = (
            Injections(Interval(zero, subtract(_k, one)), Edges(_G)))
        if (InSet(EdgeSequence(_W), injections_set).proven()
            and InSet(_W, Walks(_k, _G)).proven()):
            from . import trails_membership_folding_components
            return trails_membership_folding_components.instantiate(
                    {G: _G, k: _k, W: _W},
                    auto_simplify=False)
        
        from . import trails_membership_folding
        return trails_membership_folding.instantiate(
            {G: _G, k: _k, W: _W}, auto_simplify=False)

    @relation_prover
    def deduce_in_bool(self, **defaults_config):
        from . import trails_membership_is_bool
        _G_sub = self.domain.graph
        _k_sub = self.domain.length
        _T_sub = self.element
        return trails_membership_is_bool.instantiate(
            {G:_G_sub, k:_k_sub, T:_T_sub}, auto_simplify=False)

    @prover
    def derive_element_in_walks(self, **defaults_config):
        from . import trails_within_walks
        _G      = self.domain.graph
        _k      = self.domain.length
        return (trails_within_walks.instantiate(
            {G:_G, k:_k}, auto_simplify=False)
            .derive_superset_membership(self.element, auto_simplify=False))


class ClosedTrailsMembership(SetMembership):
    '''
    Defines methods that apply to membership in the set of length-k
    closed trails in the simple graph G, denoted ClosedTrails(k, G).
    See related membership classes above and below for Trails, Walks,
    etc.
    '''

    def __init__(self, element, domain):
        SetMembership.__init__(self, element, domain)

    def side_effects(self, judgment):
        '''
        Yield side-effects when proving 'W in ClosedTrails(k, G)' for
        k in Natural and G in Graphs.
        '''
        yield self.derive_element_in_closed_walks

    @equality_prover('defined', 'define')
    def definition(self, **defaults_config):
        '''
        From self = [elem in ClosedTrails(k, G)], deduce and return:
        [elem in ClosedTrails(k, G)]
        = elem in
        {W | EdgeSequence(W) in Injections([0, ..., k-1], Edges(G))}
        for {W in ClosedWalks(k, G)}.
        W being in ClosedWalks(k, G) takes care of the requirement that 
        consecutive elements of the vertex sequence are adjacent in
        the graph G.
        '''
        from . import closed_trails_membership_def
        element = self.element
        _G_sub  = self.domain.graph
        _k_sub  = self.domain.length
        return closed_trails_membership_def.instantiate(
                {G: _G_sub, k: _k_sub, T: element },auto_simplify=False)

    def as_defined(self):
        '''
        From self = [elem in ClosedTrails(k, G)],
        return the expression (NOT a judgment):
        elem in {W | EdgeSequence(W) in
                 Injections([0, ..., k-1], Edges(G))}
        for {W in ClosedWalks(k, G)}
        '''
        element = self.element
        _G      = self.domain.graph
        _k      = self.domain.length
        return InSet(element,
               SetOfAll(W, W,
               conditions = [
                   InSet(EdgeSequence(W),
                   Injections(Interval(zero, subtract(_k, one)), Edges(_G)))],
               domain = ClosedWalks(_k, _G)))

    @prover
    def unfold(self, **defaults_config):
        '''
        From self = [elem in ClsoedTrails(k, G)], and knowing or
        assuming self, derive and return:
        elem in {W | EdgeSequence(W) in
                 Injections([0, ..., k-1], Edges(G))}
                 for {W in ClosedWalks(k, G)}.
        '''
        from . import closed_trails_membership_unfolding
        element = self.element
        _G_sub  = self.domain.graph
        _k_sub  = self.domain.length
        return closed_trails_membership_unfolding.instantiate(
            {G: _G_sub, k: _k_sub, T: element}, auto_simplify=False)

    @prover
    def conclude(self, **defaults_config):
        '''
        Called on self = [W in ClosedTrails(k, G)], derive and return
        self, knowing or assuming at least one of the following:
        (1) W in ClosedWalks(k, G) AND
            EdgeSeq(W) in Injections([0,...,k-1], Edges(G))
        (2) W in {W | EdgeSequence(W) in
                 Injections([0, ..., k-1], Edges(G))}
                 for {W in ClosedWalks(k, G)}
        '''
        _W = self.element
        _G  = self.domain.graph
        _k  = self.domain.length
        injections_set = (
            Injections(Interval(zero, subtract(_k, one)), Edges(_G)))
        if (InSet(EdgeSequence(_W), injections_set).proven()
            and InSet(_W, ClosedWalks(_k, _G)).proven()):
            from . import closed_trails_membership_folding_components
            return (closed_trails_membership_folding_components
                    .instantiate({G: _G, k: _k, W: _W},
                    auto_simplify=False))
        
        from . import closed_trails_membership_folding
        return closed_trails_membership_folding.instantiate(
            {G: _G, k: _k, W: _W}, auto_simplify=False)

    @relation_prover
    def deduce_in_bool(self, **defaults_config):
        from . import closed_trails_membership_is_bool
        _G_sub = self.domain.graph
        _k_sub = self.domain.length
        _T_sub = self.element
        return closed_trails_membership_is_bool.instantiate(
            {G:_G_sub, k:_k_sub, T:_T_sub}, auto_simplify=False)

    @prover
    def derive_element_in_closed_walks(self, **defaults_config):
        from . import closed_trails_within_closed_walks
        _G      = self.domain.graph
        _k      = self.domain.length
        return (closed_trails_within_closed_walks.instantiate(
            {G:_G, k:_k}, auto_simplify=False)
            .derive_superset_membership(self.element, auto_simplify=False))


class PathsOfMembership(SetMembership):
    '''
    Defines methods that apply to membership in the set
    of (possibly a-b) paths in the simple finite graph G, denoted
    PathsOf(G) or possibly PathsOf(G, a -> b).
    See related membership classes above for the basic
    WalksOfMembership() class.
    '''

    def __init__(self, element, domain):
        SetMembership.__init__(self, element, domain)

    @equality_prover('defined', 'define')
    def definition(self, **defaults_config):
        '''
        From self = [P in PathsOf(G)], deduce and return the equality:
        
            [P in PathsOf(G)]
            = P in {W}_{W in WalksOf(G)} such that:
              (1) AllDistinct(W) (i.e. elements or vertices of walk W
                  are distinct)

        From self = [P in PathsOf(G, begin=a, end=b)], deduce and return
        the equality:

            [P in PathsOf(G, begin=a, end=b)]
            = P in {W}_{W in WalksOf(G, begin=a, end=b)} such that:
               (1) AllDistinct(W) (i.e. elements or vertices of walk W
                   are distinct)

        Similarly adjusted for cases where just 'begin' or just 'end'
        is specified.
        '''

        _P_sub = self.element
        _G_sub = self.domain.graph

        _has_begin = hasattr(self.domain, 'begin')
        _has_end   = hasattr(self.domain, 'end')

        if (_has_begin and _has_end):
            from . import paths_of_graph_with_ends_membership_def
            _a_sub = self.domain.begin
            _b_sub = self.domain.end
            return paths_of_graph_with_ends_membership_def.instantiate(
                    {G:_G_sub, P:_P_sub, a:_a_sub, b:_b_sub},
                    auto_simplify=False)

        if _has_begin:
            from . import paths_of_graph_with_begin_membership_def
            _a_sub = self.domain.begin
            return paths_of_graph_with_begin_membership_def.instantiate(
                    {G:_G_sub, P:_P_sub, a:_a_sub}, auto_simplify=False)

        if _has_end:
            from . import paths_of_graph_with_end_membership_def
            _b_sub = self.domain.end
            return paths_of_graph_with_end_membership_def.instantiate(
                    {G:_G_sub, P:_P_sub, b:_b_sub}, auto_simplify=False)

        from . import paths_of_graph_membership_def
        return paths_of_graph_membership_def.instantiate(
                    {G:_G_sub, P:_P_sub}, auto_simplify=False)

    def as_defined(self):
        '''
        From self = [P in PathsOf(G)], return the expression (NOT a
        judgment):
            P in {W}_{W in WalksOf(G)} such that:
            (1) AllDistinct(W) (i.e. elements or vertices of walk W
                are distinct)

        and from self = [P in PathsOf(G, begin=a, end=b)], return the
        expression (NOT a judgment):

            P in {W}_{W in WalksOf(G, begin=a, end=b)} such that:
               (1) AllDistinct(W) (i.e. elements or vertices of walk W
                   are distinct)

        Similarly adjusted for cases where just 'begin' or just 'end'
        is specified.
        '''
        from proveit.graphs import WalksOf
        element = self.element
        _G      = self.domain.graph

        _has_begin = hasattr(self.domain, 'begin')
        _has_end   = hasattr(self.domain, 'end')

        if (_has_begin and _has_end):
            from . import paths_of_graph_with_ends_membership_def
            _a = self.domain.begin
            _b = self.domain.end
            return InSet(element,
                   SetOfAll(W, W,
                            conditions = [AllDistinct(W)],
                            domain = WalksOf(_G, begin=_a, end=_b)))

        if _has_begin:
            _a = self.domain.begin
            return InSet(element,
                   SetOfAll(W, W,
                            conditions = [AllDistinct(W)],
                            domain = WalksOf(_G, begin=_a)))

        if _has_end:
            _b = self.domain.end
            return InSet(element,
                   SetOfAll(W, W,
                            conditions = [AllDistinct(W)],
                            domain = WalksOf(_G, end=_b)))

        return InSet(element,
               SetOfAll(W, W,
                        conditions = [AllDistinct(W)],
                        domain = WalksOf(_G)))

        # OLD #

        # if hasattr(self.domain, 'ends'):
        #     _a = self.domain.ends[0]
        #     _b = self.domain.ends[1]
        #     return InSet(element,
        #                  SetOfAll(W, W,
        #                           conditions = [AllDistinct(W)],
        #                           domain = WalksOf(_G, ends=(_a, _b))))
        # return InSet(element,
        #        SetOfAll(W, W,
        #        conditions = [AllDistinct(W)],
        #        domain = WalksOf(_G)))

    @prover
    def unfold(self, **defaults_config):
        '''
        From self = [P in PathsOf(G)], and knowing or assuming self,
        derive and return the claim that:

            P in {W}_{W in WalksOf(G)} such that:
            (1) AllDistinct(W) (i.e. elements or vertices of walk W
                are distinct)
        
        From self = [P in PathsOf(G, ends=(a,b))], and knowing or
        assuming self, deduce and return the claim that:

            P in {W}_{W in WalksOf(G, ends=(a,b))} such that:
            (1) AllDistinct(W) (i.e. elements or vertices of walk W
                are distinct)
        '''

        _P_sub = self.element
        _G_sub = self.domain.graph

        _has_begin  = hasattr(self.domain, 'begin')
        _has_end    = hasattr(self.domain, 'end')
        _has_length = hasattr(self.domain, 'length')

        if (_has_begin and _has_end):
            from . import paths_of_graph_with_ends_membership_unfolding
            _a_sub = self.domain.begin
            _b_sub = self.domain.end
            return paths_of_graph_with_ends_membership_unfolding.instantiate(
                    {G:_G_sub, P:_P_sub, a:_a_sub, b:_b_sub},
                    auto_simplify=False)

        if (_has_begin and _has_length):
            from . import (
                paths_of_graph_with_begin_and_len_membership_unfolding)
            _a_sub = self.domain.begin
            _l_sub = self.domain.length
            return (
                paths_of_graph_with_begin_and_len_membership_unfolding.
                    instantiate(
                    {G:_G_sub, P:_P_sub, a:_a_sub, l:_l_sub},
                    auto_simplify=False))

        if _has_begin:
            from . import paths_of_graph_with_begin_membership_unfolding
            _a_sub = self.domain.begin
            return paths_of_graph_with_begin_membership_unfolding.instantiate(
                    {G:_G_sub, P:_P_sub, a:_a_sub}, auto_simplify=False)

        if _has_end:
            from . import paths_of_graph_with_end_membership_unfolding
            _b_sub = self.domain.end
            return paths_of_graph_with_end_membership_unfolding.instantiate(
                    {G:_G_sub, P:_P_sub, b:_b_sub}, auto_simplify=False)

        from . import paths_of_graph_membership_unfolding
        return paths_of_graph_membership_unfolding.instantiate(
                    {G:_G_sub, P:_P_sub}, auto_simplify=False)

    @prover
    def conclude(self, **defaults_config):
        '''
        Called on self = [P in PathsOf(G)], and knowing or assuming
        that:

            P in {W}_{W in WalksOf(G)} such that:
            (1) AllDistinct(W) (i.e. elements or vertices of walk W
                are distinct)

        derive and return self.

        Called on self = [P in PathsOf(G, ends=(a,b))], and knowing or
        assuming that:

            P in {W}_{W in WalksOf(G, ends=(a, b))} such that:
            (1) AllDistinct(W) (i.e. elements or vertices of walk W
                are distinct)

        derive and return self.

        Called on self = [(v) in PathsOf(G)], and knowing or assuming
        that v in Vertices(G), derive and return self.

        Variations also include cases when PathsOf(G) include a 
        length parameter, such as PathsOf(G, length=k).
        '''
        from proveit import ExprTuple
        
        _P_sub = self.element
        _G_sub = self.domain.graph

        _single_vertex = (isinstance(_P_sub, ExprTuple)
                          and _P_sub.is_single())
        _has_begin = hasattr(self.domain, 'begin')
        _has_end   = hasattr(self.domain, 'end')
        _has_length = hasattr(self.domain, 'length')

        if (_has_begin and _has_end):
            if _single_vertex:
                from . import vertex_is_path_with_ends
                _v_sub = _P_sub[0]
                return vertex_is_path_with_ends.instantiate(
                    {G:_G_sub, v:_v_sub})
            from . import paths_of_graph_with_ends_membership_folding
            _a_sub = self.domain.begin
            _b_sub = self.domain.end
            return paths_of_graph_with_ends_membership_folding.instantiate(
                    {G:_G_sub, P:_P_sub, a:_a_sub, b:_b_sub},
                    auto_simplify=False)

        if (_has_begin and _has_length):
            if _single_vertex:
                from . import vertex_is_path_with_begin_and_len_0
                _v_sub = _P_sub[0]
                return vertex_is_path_with_begin_and_len_0.instantiate(
                    {G:_G_sub, v:_v_sub})
            from . import paths_of_graph_with_begin_and_len_membership_folding
            _a_sub = self.domain.begin
            _l_sub = self.domain.length
            return (paths_of_graph_with_begin_and_len_membership_folding.
                    instantiate(
                    {G:_G_sub, P:_P_sub, a:_a_sub, l:_l_sub},
                    auto_simplify=False))

        if _has_begin:
            if _single_vertex:
                from . import vertex_is_path_with_begin
                _v_sub = _P_sub[0]
                return vertex_is_path_with_begin.instantiate(
                    {G:_G_sub, v:_v_sub})
            from . import paths_of_graph_with_begin_membership_folding
            _a_sub = self.domain.begin
            return paths_of_graph_with_begin_membership_folding.instantiate(
                    {G:_G_sub, P:_P_sub, a:_a_sub}, auto_simplify=False)

        if _has_end:
            if _single_vertex:
                from . import vertex_is_path_with_end
                _v_sub = _P_sub[0]
                return vertex_is_path_with_end.instantiate(
                    {G:_G_sub, v:_v_sub})
            from . import paths_of_graph_with_end_membership_folding
            _b_sub = self.domain.end
            return paths_of_graph_with_end_membership_folding.instantiate(
                    {G:_G_sub, P:_P_sub, b:_b_sub}, auto_simplify=False)

        # Neither end specified
        if _single_vertex:
            from . import vertex_is_path
            _v_sub = _P_sub[0]
            return vertex_is_path.instantiate(
                {G:_G_sub, v:_v_sub})
        from . import paths_of_graph_membership_folding
        return paths_of_graph_membership_folding.instantiate(
                    {G:_G_sub, P:_P_sub}, auto_simplify=False)

    @relation_prover
    def deduce_in_bool(self, **defaults_config):

        _P_sub = self.element
        _G_sub = self.domain.graph

        _has_begin = hasattr(self.domain, 'begin')
        _has_end   = hasattr(self.domain, 'end')

        if (_has_begin and _has_end):
            from . import paths_of_graph_with_ends_membership_is_bool
            _a_sub = self.domain.begin
            _b_sub = self.domain.end
            return paths_of_graph_with_ends_membership_is_bool.instantiate(
                    {G:_G_sub, P:_P_sub, a:_a_sub, b:_b_sub},
                    auto_simplify=False)

        if _has_begin:
            from . import paths_of_graph_with_begin_membership_is_bool
            _a_sub = self.domain.begin
            return paths_of_graph_with_begin_membership_is_bool.instantiate(
                    {G:_G_sub, P:_P_sub, a:_a_sub}, auto_simplify=False)

        if _has_end:
            from . import paths_of_graph_with_end_membership_is_bool
            _b_sub = self.domain.end
            return paths_of_graph_with_end_membership_is_bool.instantiate(
                    {G:_G_sub, P:_P_sub, b:_b_sub}, auto_simplify=False)

        from . import paths_of_graph_membership_is_bool
        return paths_of_graph_membership_is_bool.instantiate(
                    {G:_G_sub, P:_P_sub}, auto_simplify=False)


class PathsMembership(SetMembership):
    '''
    Defines methods that apply to membership in the set of length-k
    paths in the simple graph G, denoted Paths(k, G). A path in G is
    a walk in which no vertex (and thus no edge) is repeated.
    See related membership classes above for Walks and Trails.
    '''

    def __init__(self, element, domain):
        SetMembership.__init__(self, element, domain)

    def side_effects(self, judgment):
        '''
        Yield side-effects when proving 'W in Paths(k, G)' for
        k in Natural and G in Graphs.
        '''
        yield self.derive_element_in_trails

    @equality_prover('defined', 'define')
    def definition(self, **defaults_config):
        '''
        From self = [elem in Paths(k, G)], deduce and return:
        [elem in Paths(k, G)]
        = elem in {W | W in Injections([0, ..., k], Vertices(G))}
                  for {W in Walks(k, G)}.
        W being in Walks(k, G) takes care of the requirement that 
        consecutive elements of the vertex sequence are adjacent in the
        graph G.
        '''
        from . import paths_membership_def
        element = self.element
        _G_sub  = self.domain.graph
        _k_sub  = self.domain.length
        return paths_membership_def.instantiate(
                {G: _G_sub, k: _k_sub, P: element },auto_simplify=False)

    def as_defined(self):
        '''
        From self = [elem in Paths(k, G)],
        return the expression (NOT a judgment):
        elem in {W | W in Injections([0, ..., k], Vertices(G))}
                for {W in Walks(k, G)}.
        '''
        element = self.element
        _G      = self.domain.graph
        _k      = self.domain.length
        return InSet(element,
               SetOfAll(W, W,
               conditions = [
                   InSet(W,
                   Injections(Interval(zero, _k), Vertices(_G)))],
               domain = Walks(_k, _G)))

    @prover
    def unfold(self, **defaults_config):
        '''
        From self = [elem in Paths(k, G)], and knowing or assuming
        self, derive and return:
        elem in {W | W in Injections([0, ..., k], Vertices(G))}
                for {W in Walks(k, G)}.
        '''
        from . import paths_membership_unfolding
        element = self.element
        _G_sub  = self.domain.graph
        _k_sub  = self.domain.length
        return paths_membership_unfolding.instantiate(
            {G: _G_sub, k: _k_sub, P: element}, auto_simplify=False)

    @prover
    def conclude(self, **defaults_config):
        '''
        Called on self = [P in Paths(k, G)], derive and return
        self, knowing or assuming at least one of the following:
        (1) P in Walks(k, G) AND
            P in Injections([0,...,k], Vertices(G))
        (2) P in {W | W in Injections([0, ..., k], Vertices(G))}
                 for {W in Walks(k, G)}
        '''
        _W = self.element
        _G  = self.domain.graph
        _k  = self.domain.length
        injections_set = Injections(Interval(zero, _k), Vertices(_G))
        if (InSet(_W, injections_set).proven()
            and InSet(_W, Walks(_k, _G)).proven()):
            from . import paths_membership_folding_components
            return paths_membership_folding_components.instantiate(
                    {G: _G, k: _k, W: _W},
                    auto_simplify=False)
        from . import paths_membership_folding
        return paths_membership_folding.instantiate(
            {G: _G, k: _k, W: _W}, auto_simplify=False)

    @relation_prover
    def deduce_in_bool(self, **defaults_config):
        from . import paths_membership_is_bool
        _G_sub = self.domain.graph
        _k_sub = self.domain.length
        _P_sub = self.element
        return paths_membership_is_bool.instantiate(
            {G:_G_sub, k:_k_sub, P:_P_sub}, auto_simplify=False)

    @prover
    def derive_element_in_trails(self, **defaults_config):
        from . import paths_within_trails
        _G      = self.domain.graph
        _k      = self.domain.length
        return (paths_within_trails.instantiate(
            {G:_G, k:_k}, auto_simplify=False)
            .derive_superset_membership(self.element, auto_simplify=False))


class CircuitsMembership(SetMembership):
    '''
    Defines methods that apply to membership in the set of length-k
    circuits in the simple graph G, denoted Circuits(k, G). A circuit
    in G is a closed trail -- i.e., a closed walk in which no edge is
    repeated.
    '''

    def __init__(self, element, domain):
        SetMembership.__init__(self, element, domain)

    def side_effects(self, judgment):
        '''
        Yield side-effects when proving 'C in Circuits(k, G)' for
        Natural k >= 3 and G in Graphs.
        '''
        yield self.derive_element_in_closed_trails

    @equality_prover('defined', 'define')
    def definition(self, **defaults_config):
        '''
        From self = [elem in Circuits(k, G)], with k >= 3, deduce
        and return:
        [elem in Circuits(k, G)] = elem in ClosedWalks(k, G).
        '''
        from . import circuits_membership_def
        element = self.element
        _G_sub  = self.domain.graph
        _k_sub  = self.domain.length
        return circuits_membership_def.instantiate(
                {G: _G_sub, k: _k_sub, C: element },auto_simplify=False)

    def as_defined(self):
        '''
        From self = [elem in Circuits(k, G)], return the expression
        (NOT a judgment):
                           elem in ClosedWalks(k, G).
        '''
        element = self.element
        _G      = self.domain.graph
        _k      = self.domain.length
        return InSet(element, ClosedWalks(_k, _G))

    @prover
    def unfold(self, **defaults_config):
        '''
        From self = [elem in Circuits(k, G)], and knowing or assuming
        self and k >= 3, derive and return: elem ClosedWalks(k, G).
        '''
        from . import circuits_membership_unfolding
        element = self.element
        _G_sub  = self.domain.graph
        _k_sub  = self.domain.length
        return circuits_membership_unfolding.instantiate(
            {G: _G_sub, k: _k_sub, C: element}, auto_simplify=False)

    @prover
    def conclude(self, **defaults_config):
        '''
        Called on self = [C in Circuits(k, G)], derive and return
        self, knowing or assuming BOTH of the following:
        (1) k >= 3
        (2) C in ClosedTrails(k, G)
        '''
        _C = self.element
        _G  = self.domain.graph
        _k  = self.domain.length
        from . import circuits_membership_folding
        return circuits_membership_folding.instantiate(
            {G: _G, k: _k, C: _C}, auto_simplify=False)

    @relation_prover
    def deduce_in_bool(self, **defaults_config):
        from . import circuits_membership_is_bool
        _G_sub = self.domain.graph
        _k_sub = self.domain.length
        _C_sub = self.element
        return circuits_membership_is_bool.instantiate(
            {G:_G_sub, k:_k_sub, C:_C_sub}, auto_simplify=False)

    @prover
    def derive_element_in_closed_trails(self, **defaults_config):
        from . import circuits_within_closed_trails
        _G      = self.domain.graph
        _k      = self.domain.length
        return (circuits_within_closed_trails.instantiate(
            {G:_G, k:_k}, auto_simplify=False)
            .derive_superset_membership(self.element, auto_simplify=False))


class EulerianCircuitsMembership(SetMembership):
    '''
    Defines methods that apply to membership in the set of Eulerian
    circuits in the simple graph G, denoted EulerianCircuits(G). An
    Eulieran circuit in G is a circuit that uses every edge (and thus
    the length of an Eulerian circuit in G is always ||G||, i.e., the
    number of edges in G (also called the size of G).
    '''

    def __init__(self, element, domain):
        SetMembership.__init__(self, element, domain)

    def side_effects(self, judgment):
        '''
        Yield side-effects when proving 'C in Circuits(k, G)' for
        Natural k >= 3 and G in Graphs.
        '''
        yield self.derive_element_in_closed_walks

    @equality_prover('defined', 'define')
    def definition(self, **defaults_config):
        '''
        From self = [elem in EulerianCircuits(G)], deduce and return:
        [elem in EulerianCircuits(G)] = [elem in Circuits(||G||, G)].
        '''
        from . import eulerian_circuits_membership_def
        element = self.element
        _G_sub  = self.domain.graph
        return eulerian_circuits_membership_def.instantiate(
                {G: _G_sub, C: element },auto_simplify=False)

    def as_defined(self):
        '''
        From self = [elem in EulerianCircuits(G)], return the
        expression (NOT a judgment): elem in Circuits(||G||, G).
        '''
        element = self.element
        _G      = self.domain.graph
        return InSet(element, Circuits(Size(_G), _G))

    @prover
    def unfold(self, **defaults_config):
        '''
        From self = [elem in EulerianCircuits(G)], and knowing or
        assuming self, derive and return: elem Circuits(||G||, G).
        '''
        from . import eulerian_circuits_membership_unfolding
        element = self.element
        _G_sub  = self.domain.graph
        return eulerian_circuits_membership_unfolding.instantiate(
            {G: _G_sub, C: element}, auto_simplify=False)

    @prover
    def conclude(self, **defaults_config):
        '''
        From self = [C in EulerianCircuits(G)], derive and return
        self, knowing or assuming that: C in Circuits(||G||, G).
        '''
        _C = self.element
        _G  = self.domain.graph
        from . import eulerian_circuits_membership_folding
        return eulerian_circuits_membership_folding.instantiate(
            {G: _G, C: _C}, auto_simplify=False)

    @relation_prover
    def deduce_in_bool(self, **defaults_config):
        from . import eulerian_circuits_membership_is_bool
        _G_sub = self.domain.graph
        _C_sub = self.element
        return eulerian_circuits_membership_is_bool.instantiate(
            {G:_G_sub, C:_C_sub}, auto_simplify=False)

    @prover
    def derive_element_in_closed_walks(self, **defaults_config):
        from . import eulerian_circuits_within_closed_walks
        _G      = self.domain.graph
        return (eulerian_circuits_within_closed_walks.instantiate(
            {G:_G}, auto_simplify=False)
            .derive_superset_membership(self.element, auto_simplify=False))


class CyclesMembership(SetMembership):
    '''
    Defines methods that apply to membership in the set of length-k
    cycles in the simple graph G, denoted Cycles(k, G). A cycle in G
    is circuit (i.e., a closed trail) in which no vertex is repeated.
    '''

    def __init__(self, element, domain):
        SetMembership.__init__(self, element, domain)

    def side_effects(self, judgment):
        '''
        Yield side-effects when proving 'C in Cycles(k, G)' for
        Natural k >= 3 and G in Graphs.
        '''
        yield self.derive_element_in_circuits

    @equality_prover('defined', 'define')
    def definition(self, **defaults_config):
        '''
        From self = [elem in Cycles(k, G)], with k >= 3, deduce
        and return:
            [elem in Cycles(k, G)]
                = elem in {W in Circuits(k, G) |
                           W|_{0,1,...,k-1} in Paths(k-1, G)}.

        That is, an elem in Cycles(k, G) is equal to an elem being in
        the set of Circuits(k, G) whose restriction to domain
        {0,1,...,k-1} gives a path of length (k-1) in G.
        '''
        from . import cycles_membership_def
        element = self.element
        _G_sub  = self.domain.graph
        _k_sub  = self.domain.length
        return cycles_membership_def.instantiate(
                {G: _G_sub, k: _k_sub, C: element },auto_simplify=False)

    def as_defined(self):
        '''
        From self = [elem in Cycles(k, G)], return the expression
        (NOT a judgment):
            elem in {W in Circuits(k, G) |
                     W|_{0,1,...,k-1} in Paths(k-1, G)}.
        '''
        element = self.element
        _G      = self.domain.graph
        _k      = self.domain.length
        return (InSet(element,
                SetOfAll(W, W,
                conditions = [
                    InSet(Restriction(W, Interval(zero, subtract(_k, one))),
                          Paths(subtract(_k, one), _G))],
                domain = Circuits(_k, _G))))

    @prover
    def unfold(self, **defaults_config):
        '''
        From self = [elem in Cycles(k, G)], and knowing or assuming
        self and k >= 3, derive and return:
            elem in {W in Circuits(k, G) |
                     W|_{0,1,...,k-1} in Paths(k-1, G)}.
        '''
        from . import cycles_membership_unfolding
        element = self.element
        _G_sub  = self.domain.graph
        _k_sub  = self.domain.length
        return cycles_membership_unfolding.instantiate(
            {G: _G_sub, k: _k_sub, C: element}, auto_simplify=False)

    @prover
    def conclude(self, **defaults_config):
        '''
        Called on self = [C in Cycles(k, G)], derive and return
        self, knowing or assuming BOTH of the following:
        (1) k >= 3
        (2) C in {W in Circuits(k, G) |
                  W|_{0,1,...,k-1} in Paths(k-1, G)}
        '''
        _C = self.element
        _G  = self.domain.graph
        _k  = self.domain.length
        from . import cycles_membership_folding
        return cycles_membership_folding.instantiate(
            {G: _G, k: _k, C: _C}, auto_simplify=False)

    @relation_prover
    def deduce_in_bool(self, **defaults_config):
        from . import cycles_membership_is_bool
        _G_sub = self.domain.graph
        _k_sub = self.domain.length
        _C_sub = self.element
        return cycles_membership_is_bool.instantiate(
            {G:_G_sub, k:_k_sub, C:_C_sub}, auto_simplify=False)

    @prover
    def derive_element_in_circuits(self, **defaults_config):
        '''
        Usually called as a side effect when proving C in Cycles(k, G):
        derive C in Circuits(k, G).
        '''
        from . import cycles_within_circuits
        _G      = self.domain.graph
        _k      = self.domain.length
        return (cycles_within_circuits.instantiate(
            {G:_G, k:_k}, auto_simplify=False)
            .derive_superset_membership(self.element, auto_simplify=False))

