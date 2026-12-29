import sys
from PyQt5.QtWidgets import QApplication, QColorDialog, QMainWindow, QSplitter, QTreeWidget, QSpacerItem, QSizePolicy, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox, QScrollBar, QHeaderView, QMenu, QGridLayout
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational, expand, simplify, integrate
import random
import math
from sympy import Rational
from fractions import Fraction as frac
from random import randint
from PyQt5.QtGui import QTextCursor
from PyQt5.QtGui import QFont
import hashlib
import uuid
import os
from sympy import symbols, Eq, solve
import numpy as np
from PyQt5.QtGui import QIcon
from math import factorial
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QTextDocument
from subprocess import run, CalledProcessError
import shutil
from PyQt5.QtWidgets import QProgressBar
from docx import Document
from PyQt5 import QtGui
import re
import pandas as pd
from PyQt5.QtGui import QPixmap
import subprocess
import platform
import json
from decimal import Decimal, ROUND_HALF_UP
from PyQt5.QtWidgets import QComboBox, QPushButton, QVBoxLayout, QWidget
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QSpinBox, QTreeWidget, QTreeWidgetItem, QCheckBox, QTextEdit, QPushButton, QHBoxLayout
from random import randint, choice, shuffle
from sympy import latex
from fractions import Fraction
from collections import Counter
from random import sample
import shutil
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTableWidget, QTableWidgetItem, QVBoxLayout, QWidget
from PyQt5.QtCore import Qt
import qrcode
import json
import glob
import os
import platform
import subprocess
import hashlib
import base64
from datetime import datetime, timedelta
from PyQt5.QtWidgets import (QApplication, QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox)
from sympy import symbols, solve, Lt
import re
import pyperclip
import warnings
warnings.filterwarnings("ignore", category=FutureWarning)


def _p4_wrap(noidungcauhoi, loigiai):
    return ('\\begin{minipage}{\\textwidth} \n'
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
            '\\end{ex}\n \\end{minipage} \n\n')

def bt_dang18_p4_b1_c8_hh6(self):
    layout = random.choice([1, 2])
    if layout == 1:
        m_v, n_h, p_ex = 3, 2, 0
        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\draw[line width=1pt] (1.0,0.2)--(1.0,3.2) node[above] {$d_1$};\n'
            '\\draw[line width=1pt] (2.4,0.2)--(2.4,3.2) node[above] {$d_2$};\n'
            '\\draw[line width=1pt] (3.8,0.2)--(3.8,3.2) node[above] {$d_3$};\n'
            '\\draw[line width=1pt] (0.2,1.0)--(4.6,1.0) node[right] {$n_1$};\n'
            '\\draw[line width=1pt] (0.2,2.4)--(4.6,2.4) node[right] {$n_2$};\n'
            '\\draw[line width=1pt, dashed] (0.3,0.4)--(4.5,3.0) node[above right] {$v$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )
        total_inter = m_v * n_h + (m_v + n_h - 2 * p_ex)
        par_pairs = int(sp.binomial(m_v, 2) + sp.binomial(n_h, 2))
        noidungcauhoi = (
            'Một khu đô thị mới có bản quy hoạch đường thẳng như hình vẽ: gồm $3$ tuyến đường thẳng song song theo hướng Bắc – Nam ($d_1, d_2, d_3$), $2$ tuyến đường thẳng song song theo hướng Đông – Tây ($n_1, n_2$) và $1$ tuyến đường vành đai thẳng $v$ cắt chéo qua khu vực (không đi qua ngã tư nào giữa $d_i$ và $n_j$).\\\\\n%s\n'
            '\\begin{enumEX}[a)]{1}\n'
            '\\item Liệt kê tất cả các cặp tuyến đường song song với nhau và tính số ngã tư do $d_1, d_2, d_3$ cắt $n_1, n_2$ tạo thành.\n'
            '\\item Tính tổng số ngã tư có trên toàn bộ bản quy hoạch (tính cả các giao điểm với tuyến $v$).\n'
            '\\end{enumEX}'
        ) % tikz
        loigiai = (
            '\\begin{enumEX}[a)]{1}\n'
            '\\item Các cặp tuyến đường song song là: $(d_1, d_2)$, $(d_2, d_3)$, $(d_1, d_3)$ và $(n_1, n_2)$ (tổng cộng có $%d$ cặp đường thẳng song song).\\\\\n'
            'Mỗi tuyến đường trong $3$ tuyến Bắc – Nam đều cắt cả $2$ tuyến Đông – Tây, nên số ngã tư tạo bởi hai nhóm này là: $3 \\cdot 2 = 6$ (ngã tư).\n'
            '\\item Tuyến đường vành đai $v$ cắt $3$ tuyến Bắc – Nam tại $3$ ngã tư mới và cắt $2$ tuyến Đông – Tây tại $2$ ngã tư mới (vì không đi qua $6$ ngã tư sẵn có).\\\\\n'
            'Vậy tổng số ngã tư trên toàn bộ bản quy hoạch là: $6 + 3 + 2 = %d$ (ngã tư).\n'
            '\\end{enumEX}'
        ) % (par_pairs, total_inter)
    else:
        m_v, n_h, p_ex = 4, 3, 2
        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=0.95, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\draw[line width=1pt] (1.0,0.2)--(1.0,3.2) node[above] {$d_1$};\n'
            '\\draw[line width=1pt] (2.0,0.2)--(2.0,3.2) node[above] {$d_2$};\n'
            '\\draw[line width=1pt] (3.0,0.2)--(3.0,3.2) node[above] {$d_3$};\n'
            '\\draw[line width=1pt] (4.0,0.2)--(4.0,3.2) node[above] {$d_4$};\n'
            '\\draw[line width=1pt] (0.2,0.8)--(4.8,0.8) node[right] {$n_1$};\n'
            '\\draw[line width=1pt] (0.2,1.6)--(4.8,1.6) node[right] {$n_2$};\n'
            '\\draw[line width=1pt] (0.2,2.4)--(4.8,2.4) node[right] {$n_3$};\n'
            '\\draw[line width=1pt, dashed] (0.2,0.4)--(4.6,2.6) node[above right] {$v$};\n'
            '\\fill (1.0,0.8) circle (1.4pt);\n'
            '\\fill (3.0,1.6) circle (1.4pt);\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )
        grid_pts = m_v * n_h
        new_pts = (m_v - p_ex) + (n_h - p_ex)
        total_inter = grid_pts + new_pts
        par_pairs = int(sp.binomial(m_v, 2) + sp.binomial(n_h, 2))
        noidungcauhoi = (
            'Một khu đô thị có bản quy hoạch đường thẳng như hình vẽ: gồm $4$ tuyến đường thẳng song song Bắc – Nam ($d_1, d_2, d_3, d_4$), $3$ tuyến đường thẳng song song Đông – Tây ($n_1, n_2, n_3$) và $1$ tuyến đường vành đai thẳng $v$ đi qua đúng $2$ ngã tư có sẵn (giao của $d_1, n_1$ và giao của $d_3, n_2$, được tô đậm).\\\\\n%s\n'
            '\\begin{enumEX}[a)]{1}\n'
            '\\item Tính số cặp tuyến đường song song với nhau và số ngã tư do các tuyến đường Bắc – Nam và Đông – Tây tạo thành.\n'
            '\\item Tính tổng số ngã tư trên toàn bộ bản quy hoạch (kể cả các giao điểm mới do tuyến $v$ tạo ra).\n'
            '\\end{enumEX}'
        ) % tikz
        loigiai = (
            '\\begin{enumEX}[a)]{1}\n'
            '\\item Trong $4$ tuyến Bắc – Nam có $\\dfrac{4 \\cdot 3}{2} = 6$ cặp song song; trong $3$ tuyến Đông – Tây có $\\dfrac{3 \\cdot 2}{2} = 3$ cặp song song. Tổng cộng có $6 + 3 = %d$ cặp đường thẳng song song.\\\\\n'
            'Số ngã tư do các tuyến Bắc – Nam và Đông – Tây tạo thành là: $4 \\cdot 3 = %d$ (ngã tư).\n'
            '\\item Tuyến đường $v$ đã đi qua $2$ ngã tư có sẵn nên đã đi qua $2$ tuyến Bắc – Nam ($d_1, d_3$) và $2$ tuyến Đông – Tây ($n_1, n_2$) ngay tại hai ngã tư đó.\\\\\n'
            'Do đó tuyến $v$ chỉ tạo thêm giao điểm mới khi cắt $4 - 2 = 2$ tuyến Bắc – Nam còn lại ($d_2, d_4$) và $3 - 2 = 1$ tuyến Đông – Tây còn lại ($n_3$), tức là thêm $2 + 1 = %d$ (ngã tư mới).\\\\\n'
            'Vậy tổng số ngã tư trên toàn bộ bản quy hoạch là: $%d + %d = %d$ (ngã tư).\n'
            '\\end{enumEX}'
        ) % (par_pairs, grid_pts, new_pts, grid_pts, new_pts, total_inter)
    return _p4_wrap(noidungcauhoi, loigiai)
