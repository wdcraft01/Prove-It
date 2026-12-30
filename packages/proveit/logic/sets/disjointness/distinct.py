from proveit import Function, Literal


class Distinct(Function):
    '''
    The Distinct operation defines a property for any collection.
    It evaluates to True iff the elements are all unique;
    that is, any pair of the given elements are not equal to each other.
    '''
    _operator_ = Literal('distinct', r'\textrm{distinct}', theory=__file__)

    def __init__(self, *elements, styles=None):
        Function.__init__(self, Distinct._operator_, elements,
                          styles=styles)


class AllDistinct(Function):
    '''
    AllDistinct(S) represents the claim that all items of the
    sequence S are distinct --- i.e., for a sequence
    S = (x_1, ..., x_n),

        for all i, j in {1, ..., n}, i != j => x_i != x_j.

    For example, AllDistinct((1, 2, 3)) is True, while
    AllDistinct((1, 2, 2)) is False. S should be an ExprTuple (or an
    abstract variable standing for one). AllDistinct is NOT meant to be
    applied to a Set: the elements of a set are distinct by definition
    and {1, 2, 2} = {1, 2}, so a definition in terms of a Set
    enumeration would be inconsistent. See the all_distinct_def axiom.
    This is closely related to the Distinct() class defined further
    above, which accepts a variable number of arguments, each of which
    is an 'item' to be compared to the other arguments.

    '''

    _operator_ = Literal('AllDistinct', r'\textrm{AllDistinct}',
                         theory=__file__)

    def __init__(self, S, *, styles=None):
        '''
        Initialize AllDistinct(S), the claim that all elements of S
        are distinct.

        S itself (an explicit ExprTuple, or an expression such as a
        variable standing for one) is taken as the 'operands', as in
        the Len class. Passing S positionally instead would let
        Prove-It unpack an ExprTuple into separate operands, so that
        AllDistinct(W) and AllDistinct((W)) would be the same
        expression, and substituting a tuple for W would fail.
        '''
        from proveit import ExprRange, ExprTuple
        if isinstance(S, ExprRange):
            # An ExprRange cannot represent an ExprTuple,
            # so we must want this wrapped in an ExprTuple.
            S = ExprTuple(S)
        super().__init__(AllDistinct._operator_, operands=S, styles=styles)
        self.set = self.operands  # the sequence S (name kept for compatibility)

    @classmethod
    def extract_init_arg_value(cls, arg_name, operator, operands):
        if arg_name == 'S':
            return operands

    def string(self, **kwargs):
        # Always use function-style formatting, including when the
        # operands are not an ExprTuple (e.g. AllDistinct(W)).
        return self._function_formatted('string', **kwargs)

    def latex(self, **kwargs):
        return self._function_formatted('latex', **kwargs)

    def _function_formatted(self, format_type, **kwargs):
        from proveit._core_.expression.composite.expr_tuple import ExprTuple
        formatted_operator = self.operator.formatted(format_type, fence=True)
        lparen = r'\left(' if format_type=='latex' else '('
        rparen = r'\right)' if format_type=='latex' else ')'
        if isinstance(self.operands, ExprTuple):
            # An explicit sequence, shown with its own parentheses,
            # e.g. AllDistinct((a, b, c)) or AllDistinct((x)).
            formatted_operand = self.operands.formatted(
                    format_type, fence=True, sub_fence=False)
        else:
            # An expression standing for a sequence, e.g. AllDistinct(W).
            formatted_operand = self.operands.formatted(
                    format_type, fence=False)

        return (formatted_operator + lparen + formatted_operand + rparen)
