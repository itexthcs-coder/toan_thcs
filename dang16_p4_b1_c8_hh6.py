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

def bt_dang16_p4_b1_c8_hh6(self):
    # Star-shaped orchard: 10 trees at intersections of 5 star lines (5 rows of 4 trees)
    # Outer vertices radius 2.2 centered at (2.8, 2.4): angles 90, 162, 234, 306, 18
    # Inner vertices radius 2.2 * sin(18)/sin(54) = 0.8403 at angles 54, 126, 198, 270, 342
    outer = ['A', 'B', 'C', 'D', 'E']
    inner = ['M', 'N', 'P', 'Q', 'K']
    if random.choice([True, False]):
        outer, inner = ['P', 'Q', 'R', 'S', 'T'], ['H', 'I', 'K', 'M', 'N']
    pA, pB, pC, pD, pE = outer
    pM, pN, pP, pQ, pK = inner
    rope_len = random.choice([4, 5, 6, 8])
    extra_lines = 15
    total_lines = 20
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (2.80,4.60);\n'
        '\\coordinate (B) at (0.71,3.08);\n'
        '\\coordinate (C) at (1.51,0.62);\n'
        '\\coordinate (D) at (4.09,0.62);\n'
        '\\coordinate (E) at (4.89,3.08);\n'
        '\\coordinate (M) at (3.29,3.08);\n'
        '\\coordinate (N) at (2.31,3.08);\n'
        '\\coordinate (P) at (2.00,2.14);\n'
        '\\coordinate (Q) at (2.80,1.56);\n'
        '\\coordinate (K) at (3.60,2.14);\n'
        '\\draw[line width=1pt] (A)--(C)--(E)--(B)--(D)--cycle;\n'
        '\\fill (A) circle (1.2pt) node[above] {$%s$};\n'
        '\\fill (B) circle (1.2pt) node[left] {$%s$};\n'
        '\\fill (C) circle (1.2pt) node[below left] {$%s$};\n'
        '\\fill (D) circle (1.2pt) node[below right] {$%s$};\n'
        '\\fill (E) circle (1.2pt) node[right] {$%s$};\n'
        '\\fill (M) circle (1.2pt) node[above right=1pt] {$%s$};\n'
        '\\fill (N) circle (1.2pt) node[above left=1pt] {$%s$};\n'
        '\\fill (P) circle (1.2pt) node[below left=1pt] {$%s$};\n'
        '\\fill (Q) circle (1.2pt) node[below=2pt] {$%s$};\n'
        '\\fill (K) circle (1.2pt) node[below right=1pt] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (pA, pB, pC, pD, pE, pM, pN, pP, pQ, pK)
    noidungcauhoi = (
        'Trong một khu vườn sinh thái, người ta trồng $10$ cây hoa tại $10$ giao điểm trên sơ đồ ngôi sao năm cánh (hình vẽ), tạo thành $5$ hàng lối đi thẳng, mỗi hàng gồm $4$ cây (biết ngoài $5$ hàng thẳng đó ra thì không có ba cây nào khác thẳng hàng).\\\\\n%s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Liệt kê đầy đủ $5$ bộ bốn cây thẳng hàng có trên sơ đồ.\n'
        '\\item Bác làm vườn muốn căng dây thẳng nối tất cả các cặp cây chưa nằm trên cùng một hàng nào trong $5$ hàng có sẵn (mỗi đường thẳng đi qua đúng $2$ cây dùng $1$ đoạn dây dài $%d\\text{ m}$). Tính số đường thẳng dây căng thêm, tổng số đường thẳng phân biệt đi qua ít nhất $2$ cây trên sơ đồ và tổng chiều dài dây cần dùng thêm.\n'
        '\\end{enumEX}'
    ) % (tikz, rope_len)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Năm bộ bốn cây thẳng hàng trên sơ đồ ngôi sao năm cánh là:\\\\\n'
        '$(%s, %s, %s, %s)$, $(%s, %s, %s, %s)$, $(%s, %s, %s, %s)$, $(%s, %s, %s, %s)$ và $(%s, %s, %s, %s)$.\n'
        '\\item Số cặp cây chọn từ $10$ cây là: $\\dfrac{10 \\cdot 9}{2} = 45$ (cặp).\\\\\n'
        'Mỗi hàng $4$ cây đã có sẵn chứa $\\dfrac{4 \\cdot 3}{2} = 6$ cặp cây, nên $5$ hàng có sẵn đã nối $5 \\cdot 6 = 30$ cặp cây.\\\\\n'
        'Do ngoài $5$ hàng đó ra không có ba cây nào khác thẳng hàng, nên số đường thẳng dây cần căng thêm là: $45 - 30 = %d$ (đường thẳng).\\\\\n'
        'Tổng số đường thẳng phân biệt đi qua ít nhất $2$ cây trên sơ đồ là: $5 + %d = %d$ (đường thẳng).\\\\\n'
        'Tổng chiều dài dây cần dùng thêm là: $%d \\cdot %d = %d\\text{ (m)}$.\n'
        '\\end{enumEX}'
    ) % (pA, pN, pP, pC, pA, pM, pK, pD, pB, pN, pM, pE, pB, pP, pQ, pD, pC, pQ, pK, pE, extra_lines, extra_lines, total_lines, extra_lines, rope_len, extra_lines * rope_len)
    return _p4_wrap(noidungcauhoi, loigiai)
