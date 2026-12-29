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

def bt_dang20_p4_b1_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'D', 'E', 'H', 'K', 'M', 'N', 'P', 'S'], 5)
    pA, pB, pC, pD, pS = pts
    pO = 'O'
    ctx = random.choice(['một bồn hoa công viên', 'một sân khấu ngoài trời', 'một khu đất quy hoạch'])
    # Verify coordinates exact: D=(0.8,0.8), C=(5.2,0.8), S=(3.0,3.8), A=(1.9,2.3), B=(4.1,2.3), O=(3.0,1.8)
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (D) at (0.8,0.8);\n'
        '\\coordinate (C) at (5.2,0.8);\n'
        '\\coordinate (S) at (3.0,3.8);\n'
        '\\coordinate (A) at (1.9,2.3);\n'
        '\\coordinate (B) at (4.1,2.3);\n'
        '\\coordinate (O) at (3.0,1.8);\n'
        '\\draw[line width=1pt] (0.2,0.8)--(5.8,0.8);\n'
        '\\draw[line width=1pt] (0.2,2.3)--(5.8,2.3);\n'
        '\\draw[line width=1pt] (0.51,0.4)--(3.37,4.3);\n'
        '\\draw[line width=1pt] (5.49,0.4)--(2.63,4.3);\n'
        '\\draw[line width=1pt, dashed] (1.24,2.6)--(5.64,0.6);\n'
        '\\draw[line width=1pt, dashed] (4.76,2.6)--(0.36,0.6);\n'
        '\\fill (S) circle (1.2pt) node[right=4pt] {$%s$};\n'
        '\\fill (A) circle (1.2pt) node[below left] {$%s$};\n'
        '\\fill (B) circle (1.2pt) node[below right] {$%s$};\n'
        '\\fill (C) circle (1.2pt) node[above right] {$%s$};\n'
        '\\fill (D) circle (1.2pt) node[above left] {$%s$};\n'
        '\\fill (O) circle (1.2pt) node[above=3pt] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (pS, pA, pB, pC, pD, pO)
    noidungcauhoi = (
        'Bản vẽ mặt bằng của %s có dạng hình thang $%s%s%s%s$ ($%s%s // %s%s$). Khi kéo dài hai cạnh bên $%s%s$ và $%s%s$, chúng cắt nhau tại $%s$; đồng thời hai đường chéo $%s%s$ và $%s%s$ cắt nhau tại $%s$ (như hình vẽ).\\\\\n%s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Chỉ ra cặp đường thẳng song song, tất cả các bộ ba điểm thẳng hàng trên hình và xác định giao điểm của đường thẳng $%s%s$ với $%s%s$, của đường thẳng $%s%s$ với $%s%s$.\n'
        '\\item Hỏi có tất cả bao nhiêu đường thẳng phân biệt đi qua ít nhất hai trong sáu điểm $%s, %s, %s, %s, %s, %s$? Hãy liệt kê tất cả các đường thẳng đó và kiểm chứng kết quả bằng công thức.\n'
        '\\end{enumEX}'
    ) % (ctx, pA, pB, pC, pD, pA, pB, pC, pD, pA, pD, pB, pC, pS, pA, pC, pB, pD, pO, tikz, pS, pA, pB, pC, pA, pO, pB, pD, pS, pA, pB, pC, pD, pO)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item - Cặp đường thẳng song song trên hình vẽ là $%s%s // %s%s$.\\\\\n'
        '- Tất cả các bộ ba điểm thẳng hàng là: $(%s, %s, %s)$, $(%s, %s, %s)$, $(%s, %s, %s)$ và $(%s, %s, %s)$ (tất cả $4$ bộ).\\\\\n'
        '- Giao điểm của hai đường thẳng $%s%s$ (trùng $%s%s$) và $%s%s$ là điểm $%s$; giao điểm của hai đường thẳng $%s%s$ (trùng $%s%s$) và $%s%s$ là điểm $%s$.\n'
        '\\item Sáu điểm $%s, %s, %s, %s, %s, %s$ tạo thành tất cả $7$ đường thẳng phân biệt gồm:\\\\\n'
        '- $4$ đường thẳng mỗi đường đi qua $3$ điểm: $%s%s$ (qua $%s, %s, %s$), $%s%s$ (qua $%s, %s, %s$), $%s%s$ (qua $%s, %s, %s$), $%s%s$ (qua $%s, %s, %s$).\\\\\n'
        '- $3$ đường thẳng mỗi đường đi qua $2$ điểm: $%s%s$, $%s%s$ và $%s%s$.\\\\\n'
        'Kiểm chứng bằng công thức: Nếu không có ba điểm nào thẳng hàng thì qua $6$ điểm vẽ được $\\dfrac{6 \\cdot 5}{2} = 15$ (đường thẳng). Vì có $4$ bộ ba điểm thẳng hàng (không có bộ bốn điểm nào thẳng hàng), mỗi bộ làm giảm $3 - 1 = 2$ đường thẳng, nên số đường thẳng phân biệt là: $15 - 4 \\cdot 2 = 7$ (đường thẳng).\n'
        '\\end{enumEX}'
    ) % (pA, pB, pC, pD, pS, pA, pD, pS, pB, pC, pA, pO, pC, pB, pO, pD, pS, pA, pA, pD, pB, pC, pS, pA, pO, pA, pC, pB, pD, pO, pS, pA, pB, pC, pD, pO, pS, pA, pS, pA, pD, pS, pB, pS, pB, pC, pA, pC, pA, pO, pC, pB, pD, pB, pO, pD, pA, pB, pC, pD, pS, pO)
    return _p4_wrap(noidungcauhoi, loigiai)
