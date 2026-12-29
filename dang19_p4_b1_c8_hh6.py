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

def bt_dang19_p4_b1_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'D', 'E', 'H', 'K', 'M', 'N', 'P', 'Q', 'R'], 6)
    pA, pB, pC, pP, pQ, pR = pts
    d = random.choice(['d', 'a', 'm'])
    cost = random.choice([12, 15, 18, 20, 24])
    total_lines = 13
    total_cost = total_lines * cost
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (1.0,1.0);\n'
        '\\coordinate (B) at (2.8,1.0);\n'
        '\\coordinate (C) at (4.6,1.0);\n'
        '\\coordinate (P) at (1.4,2.8);\n'
        '\\coordinate (Q) at (3.2,3.3);\n'
        '\\coordinate (R) at (4.8,2.4);\n'
        '\\draw[line width=1pt] (0.2,1.0)--(5.6,1.0) node[right] {$%s$};\n'
        '\\fill (A) circle (1.3pt) node[below] {$%s$};\n'
        '\\fill (B) circle (1.3pt) node[below] {$%s$};\n'
        '\\fill (C) circle (1.3pt) node[below] {$%s$};\n'
        '\\fill (P) circle (1.3pt) node[above left] {$%s$};\n'
        '\\fill (Q) circle (1.3pt) node[above] {$%s$};\n'
        '\\fill (R) circle (1.3pt) node[above right] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (d, pA, pB, pC, pP, pQ, pR)
    noidungcauhoi = (
        'Trên bản đồ quy hoạch (hình vẽ), có $3$ khu dân cư $%s, %s, %s$ nằm dọc theo một trục đường thẳng $%s$ và $3$ khu dân cư $%s, %s, %s$ nằm ở vùng phụ cận (biết ngoài $%s, %s, %s$ thẳng hàng thì không có ba khu dân cư nào khác thẳng hàng). Người ta dự kiến thiết kế các tuyến cáp thẳng nối từng cặp khu dân cư khác nhau (nhiều cặp cùng nằm trên một đường thẳng thì đi chung một tuyến cáp thẳng suốt đường đó).\\\\\n%s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Liệt kê tên tất cả các tuyến đường thẳng phân biệt cần thiết lập (bằng tên hai khu dân cư hoặc tên đường $%s$) và tính tổng số tuyến đường thẳng đó.\n'
        '\\item Biết chi phí khảo sát mỗi tuyến đường thẳng là $%d$ triệu đồng, tính tổng chi phí khảo sát toàn bộ mạng lưới trên. Nếu đặt thêm một trạm trung chuyển tại giao điểm của hai đường thẳng $%s%s$ và $%s%s$, hãy giải thích vì sao hai đường thẳng $%s%s$ và $%s%s$ cắt nhau tại duy nhất một điểm.\n'
        '\\end{enumEX}'
    ) % (pA, pB, pC, d, pP, pQ, pR, pA, pB, pC, tikz, d, cost, pA, pQ, pB, pP, pA, pQ, pB, pP)
    lines_list = [
        '$%s$' % d,
        '$%s%s$' % (pP, pQ), '$%s%s$' % (pQ, pR), '$%s%s$' % (pP, pR),
        '$%s%s$' % (pA, pP), '$%s%s$' % (pA, pQ), '$%s%s$' % (pA, pR),
        '$%s%s$' % (pB, pP), '$%s%s$' % (pB, pQ), '$%s%s$' % (pB, pR),
        '$%s%s$' % (pC, pP), '$%s%s$' % (pC, pQ), '$%s%s$' % (pC, pR),
    ]
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Các tuyến đường thẳng phân biệt cần thiết lập gồm:\\\\\n'
        '- Tuyến dọc theo đường $%s$ (qua $%s, %s, %s$): $1$ tuyến ($%s$).\\\\\n'
        '- Các tuyến nối cặp khu dân cư vùng phụ cận: $3$ tuyến (%s).\\\\\n'
        '- Các tuyến nối khu dân cư trên $%s$ với vùng phụ cận: $3 \\cdot 3 = 9$ tuyến (%s).\\\\\n'
        'Tổng cộng có $1 + 3 + 9 = %d$ tuyến đường thẳng phân biệt là: %s.\n'
        '\\item Tổng chi phí khảo sát toàn bộ $%d$ tuyến đường thẳng là: $%d \\cdot %d = %d$ (triệu đồng).\\\\\n'
        'Theo sơ đồ trên mặt phẳng, hai đường thẳng $%s%s$ và $%s%s$ phân biệt (vì không có ba điểm nào trong $%s, %s, %s, %s$ thẳng hàng) và đường chéo $%s%s$ cắt đường $%s%s$ nằm giữa hai đường $%s%s$ và $%s$, nên chúng có đúng $1$ điểm chung duy nhất (là giao điểm nơi đặt trạm trung chuyển).\n'
        '\\end{enumEX}'
    ) % (d, pA, pB, pC, d, ', '.join(lines_list[1:4]), d, ', '.join(lines_list[4:]), total_lines, ', '.join(lines_list), total_lines, total_lines, cost, total_cost, pA, pQ, pB, pP, pA, pB, pP, pQ, pA, pQ, pB, pP, pP, pQ, d)
    return _p4_wrap(noidungcauhoi, loigiai)
