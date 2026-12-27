# -*- coding: utf-8 -*-
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTreeWidget, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols, sqrt, evaluate, Subs, latex, Rational
import random
import math
from sympy import Rational
from fractions import Fraction as frac, Fraction
from random import randint
from PyQt5.QtGui import QTextCursor
from PyQt5.QtGui import QFont
import hashlib
import uuid
import os
from PyQt5.QtWidgets import QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox
from decimal import Decimal, ROUND_HALF_UP

def fmt_num(val):
    if isinstance(val, Decimal):
        s = format(val.normalize(), 'f')
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, float):
        s = ('%.6f' % val).rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, Rational) or isinstance(val, frac):
        if val.denominator == 1:
            return str(val.numerator)
        return '\\dfrac{%s}{%s}' % (val.numerator, val.denominator)
    return str(val)

def bt_dang18_p4_b2_c5_hh6(self):
    # Dạng 18: Bài toán thực tế phân tích tính đối xứng mặt đồng hồ $12$ giờ khi có và không có kim giờ (TikZ)
    k = random.choice([2, 3, 4, 5])
    k_opp = k + 6
    ang_k = (90 - k * 30)

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.8, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\begin{scope}[shift={(-2.6,0)}]\n'
        '\\draw[line width=1pt] (0,0) circle (1.5cm);\n'
        '\\foreach \\h in {1,...,12}{\n'
        '  \\pgfmathsetmacro{\\ang}{90 - \\h*30}\n'
        '  \\draw[line width=0.8pt] (\\ang:1.35)--(\\ang:1.5);\n'
        '  \\node at (\\ang:1.15) {$\\h$};\n'
        '}\n'
        '\\draw[line width=1.4pt, ->] (0,0)--(90:0.9);\n'
        '\\draw[line width=1.6pt, ->] (0,0)--(%s:0.62);\n'
        '\\fill (0,0) circle (1.5pt) node[below left=1pt] {$O$};\n'
        '\\node at (0,-1.95) {Lúc $%s$ giờ};\n'
        '\\end{scope}\n'
        '\\begin{scope}[shift={(2.6,0)}]\n'
        '\\draw[line width=1pt] (0,0) circle (1.5cm);\n'
        '\\foreach \\h in {1,...,12}{\n'
        '  \\pgfmathsetmacro{\\ang}{90 - \\h*30}\n'
        '  \\draw[line width=0.8pt] (\\ang:1.35)--(\\ang:1.5);\n'
        '  \\node at (\\ang:1.15) {$\\h$};\n'
        '}\n'
        '\\draw[line width=1.4pt, ->] (0,0)--(90:0.9);\n'
        '\\draw[line width=1.6pt, ->] (0,0)--(270:0.62);\n'
        '\\fill (0,0) circle (1.5pt) node[left=2pt] {$O$};\n'
        '\\node at (0,-1.95) {Lúc $6$ giờ};\n'
        '\\end{scope}\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
        % (ang_k, k)
    )

    noidungcauhoi = (
        'Quan sát mặt đồng hồ treo tường hình tròn tâm $O$ được chia đều thành $12$ vạch giờ đánh số từ $1$ đến $12$ và các kim đồng hồ tại hai thời điểm: lúc $%s$ giờ đúng và lúc $6$ giờ đúng (như hình vẽ). %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Nếu chỉ xét đường tròn và $12$ vạch chia giờ (chưa xét các chữ số và hai kim), mặt đồng hồ có tâm đối xứng $O$ hay không? Khi quay mặt đồng hồ nửa vòng quanh $O$, vạch số $%s$ trùng với vạch số nào?\n'
        '\\item Khi xét thêm cả hai kim (kim ngắn chỉ giờ, kim dài chỉ phút) nhưng bỏ qua các chữ số, tại hai thời điểm lúc $%s$ giờ đúng và lúc $6$ giờ đúng, hình đồng hồ có còn tâm đối xứng và trục đối xứng không? Hãy giải thích rõ cho từng thời điểm.\n'
        '\\end{enumEX}'
        % (k, tikz, k, k)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Khi bỏ qua các chữ số và hai kim, mặt đồng hồ gồm đường tròn tâm $O$ và $12$ vạch chia cách đều nhau ($30^\\circ$ mỗi khoảng) nên khi quay nửa vòng ($180^\\circ$, tương ứng $6$ khoảng giờ) quanh $O$, mỗi vạch giờ chồng khít lên vạch giờ đối diện. Vậy hình gồm đường tròn và $12$ vạch chia \\textbf{có tâm đối xứng $O$}.\\\\\n'
        'Khi quay nửa vòng quanh $O$, vạch số $%s$ dịch chuyển $6$ khoảng giờ nên trùng khít với vạch số $%s + 6 = %s$.\n'
        '\\item Khi xét thêm kim ngắn và kim dài (độ dài khác nhau):\\\\\n'
        '- \\textbf{Lúc $%s$ giờ đúng:} Hai kim không nằm trên một đường thẳng và có độ dài khác nhau nên khi quay nửa vòng quanh $O$ không thể chồng khít lên chính nó, đồng thời khi gấp theo đường phân giác cũng không khớp hai kim khác độ dài. Do đó hình \\textbf{không có tâm đối xứng và không có trục đối xứng}.\\\\\n'
        '- \\textbf{Lúc $6$ giờ đúng:} Hai kim thẳng hàng tạo thành một đường thẳng đi qua tâm $O$, nhưng kim dài ở phía trên (vạch $12$) và kim ngắn ở phía dưới (vạch $6$) có độ dài khác nhau, nên khi quay $180^\\circ$ quanh $O$ hai kim không chồng khít lên nhau (\\textbf{không có tâm đối xứng}). Tuy nhiên, nếu gấp đôi theo đường thẳng đứng đi qua vạch $12$ và vạch $6$ thì mỗi nửa của hai kim và vạch chia hai bên chồng khít lên nhau, nên hình \\textbf{có đúng $1$ trục đối xứng} là đường thẳng đứng qua $O$.\n'
        '\\end{enumEX}'
        % (k, k, k_opp, k)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
