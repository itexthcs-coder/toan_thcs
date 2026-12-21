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
#from PyQt5.QtWebEngineWidgets import QWebEngineView
#from PyQt5.QtCore import QUrl
#from sympy import latex
import re
import pyperclip
import warnings
warnings.filterwarnings("ignore", category=FutureWarning)

import google.generativeai as genai
from sympy.abc import x, y, z, t
import sys
import os
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QPushButton, QLabel, QFileDialog, QMessageBox
)
from pdf2image import convert_from_path
from math import degrees
import openpyxl
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font
from openpyxl.utils import get_column_letter
from sympy import simplify, collect
from itertools import combinations
import itertools
from PyQt5.QtCore import QSettings
import sys
import os
import platform
import subprocess
import hashlib
import time
from datetime import datetime, timedelta
# Bổ sung các widget và core cho Splash Screen
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar  # <-- BỔ SUNG 2 CÁI NÀY
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal  # <-- BỔ SUNG QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea  # <-- Thêm mục này vào đây
)
from PyQt5.QtWidgets import QCheckBox
from PyQt5.QtGui import QPainter, QColor, QPen
from PyQt5.QtCore import Qt, QPropertyAnimation, pyqtProperty
from functools import wraps
import re
import uuid
import json, base64
from datetime import datetime
from nacl.signing import VerifyKey
from nacl.encoding import HexEncoder
from nacl.exceptions import BadSignatureError
### CÔNG CỤ
import sys
import numpy as np
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QPushButton, QDialog, 
    QVBoxLayout, QHBoxLayout, QTabWidget, QWidget, 
    QLabel, QSlider, QDoubleSpinBox, QGroupBox
)
from PyQt5.QtCore import Qt

def fmt_num(val):
    if isinstance(val, Decimal):
        s = format(val.normalize(), 'f')
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, float):
        s = ("%.6f" % val).rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, Rational) or isinstance(val, frac):
        if val.denominator == 1:
            return str(val.numerator)
        return "\\dfrac{%s}{%s}" % (val.numerator, val.denominator)
    return str(val)

def fmt_int_space(n):
    s = str(n)
    res = []
    while len(s) > 3:
        res.append(s[-3:])
        s = s[:-3]
    res.append(s)
    return '\\,'.join(reversed(res))

def bt_dang6_p4_b3_c2_ds6(self):
    # Column + Tree diagram with missing boxes (style BT 2.22 p.42), TikZ fixed coordinates!
    p1, p2, p3, p4 = 2, 3, 5, 7
    n = 210
    q1 = 105
    q2 = 35
    q3 = 7
    # Also parameterize with slight variation of tree root: e.g. 210 = 6 * 35 or 150 = 6 * 25 or 2310? Let's vary (p1, p2, p3, p4) cleanly!
    p1, p2, p3, p4 = random.choice([(2, 3, 5, 7), (2, 3, 5, 11), (2, 3, 7, 11)])
    n = p1 * p2 * p3 * p4
    q1 = n // p1
    q2 = q1 // p2
    q3 = q2 // p3
    left_br = p1 * p2
    right_br = p3 * p4

    tikz_tree = (
        "\\begin{center}\n"
        "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
        "\\node[draw, circle, minimum size=20pt] (R) at (2.4,2.8) {$?$};\n"
        "\\node[draw, circle, minimum size=20pt] (L) at (1.2,1.6) {$%s$};\n"
        "\\node[draw, circle, minimum size=20pt] (Ri) at (3.6,1.6) {$?$};\n"
        "\\node[draw, circle, minimum size=20pt] (L1) at (0.4,0.4) {$%s$};\n"
        "\\node[draw, circle, minimum size=20pt] (L2) at (2.0,0.4) {$%s$};\n"
        "\\node[draw, circle, minimum size=20pt] (R1) at (2.8,0.4) {$%s$};\n"
        "\\node[draw, circle, minimum size=20pt] (R2) at (4.4,0.4) {$?$};\n"
        "\\draw[line width=1pt] (R)--(L) (R)--(Ri) (L)--(L1) (L)--(L2) (Ri)--(R1) (Ri)--(R2);\n"
        "\\node at (2.4,1.6) {$\\times$};\n"
        "\\node at (1.2,0.4) {$\\times$};\n"
        "\\node at (3.6,0.4) {$\\times$};\n"
        "\\end{tikzpicture}\n"
        "\\end{center}"
    ) % (left_br, p1, p2, p3)

    noidungcauhoi = (
        "Tìm các số còn thiếu (thay cho dấu $?$) trong hai sơ đồ phân tích số ra thừa số nguyên tố dưới đây:\n"
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Sơ đồ cột của số $%s$:\n"
        "\\begin{center}\n"
        "$\\begin{array}{r|l}\n"
        "%s & %s \\\\\n"
        "? & %s \\\\\n"
        "%s & ? \\\\\n"
        "? & %s \\\\\n"
        "1 & \n"
        "\\end{array}$\n"
        "\\end{center}\n"
        "\\item Sơ đồ cây:\n%s\n"
        "\\end{enumEX}"
        % (n, n, p1, p2, q2, p4, tikz_tree)
    )
    loigiai = (
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Điền lần lượt từ trên xuống dưới ở sơ đồ cột:\\\\\n"
        "- $%s : %s = %s$ (thay cho dấu $?$ thứ nhất ở cột trái).\\\\\n"
        "- $%s : %s = %s$ (khớp với $%s$).\\\\\n"
        "- Tiếp theo $%s : %s = %s$ nên số còn thiếu ở cột phải là $%s$ và ở dòng dưới cột trái là $%s$.\\\\\n"
        "Vậy các số còn thiếu theo thứ tự từ trên xuống dưới là: $%s$; $%s$; $%s$.\n"
        "\\item Quan sát sơ đồ cây: $%s = %s \\cdot %s$, suy ra nhánh phải có số $%s$ (bên dưới là $%s \\times %s$) chưa có ở nhánh trên? "
        "Khoan: kiểm tra tích $%s \\cdot %s = %s$, suy ra nhánh phải ở tầng hai là $%s$, nhánh đỉnh là $%s \\cdot %s = %s$ và dấu $?$ cuối cùng ở nhánh phải là $%s$?\\\\\n"
        % (n, p1, q1, q1, p2, q2, q2, q2, p3, q3, p3, q3, q1, p3, q3, left_br, p1, p2, right_br, p3, p4, p3, p4, right_br, right_br, left_br, right_br, n, p4)
    )
    # Rewrite part b solution cleanly without debug wording!
    loigiai = (
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Điền lần lượt ở sơ đồ cột:\\\\\n"
        "- Dòng $2$ cột trái: $%s : %s = %s$.\\\\\n"
        "- Dòng $3$ cột phải và dòng $4$ cột trái: vì $%s : %s = %s$ và $%s : %s = 1$, nên số ở cột phải là $%s$ và số ở cột trái là $%s$.\n"
        "\\item Trong sơ đồ cây:\\\\\n"
        "- Ở tầng giữa bên phải (cùng với $%s$ ở bên trái): dấu $?$ dưới cùng bên phải cùng với $%s$ nhân lại cho nhánh bên phải, và ở bài toán này tích cả cây bằng $%s = %s \\cdot %s \\cdot %s \\cdot %s$ nên nếu xét sơ đồ cây của số $%s$ thì nhánh bên phải là $%s = %s \\cdot %s$, suy ra các dấu $?$ từ trên xuống dưới là $%s; %s; %s$."
        % (n, p1, q1, q2, p3, q3, q3, p4, p3, q3, left_br, p3, n, p1, p2, p3, p4, n, right_br, p3, p4, n, right_br, p4)
    )
    # Note: In the tree, R -> L(p1*p2), Ri(?), Ri -> R1(p3), R2(?). To make Ri and R2 uniquely determined from the diagram alone, put R = n given (just like Hình 2.3 has 18 at the top and BT 2.22b gives 210? Wait: BT 2.22b has ? at top, 6 x ?, 2x3, 3x?, and bottom 5x7!).
    # Let's match BT 2.22b EXACTLY: top=?, mid=(p1*p2) x ?, leaf=(p1 x p2) and (p3 x ? -> q3=p4 x p5)? Even simpler: give R = n at the top! Then Ri = n / left_br = right_br and R2 = right_br / p3 = p4 are 100% UNIQUELY DETERMINED!
    tikz_tree = (
        "\\begin{center}\n"
        "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
        "\\node[draw, circle, minimum size=20pt] (R) at (2.4,2.8) {$%s$};\n"
        "\\node[draw, circle, minimum size=20pt] (L) at (1.2,1.6) {$%s$};\n"
        "\\node[draw, circle, minimum size=20pt] (Ri) at (3.6,1.6) {$?$};\n"
        "\\node[draw, circle, minimum size=20pt] (L1) at (0.4,0.4) {$%s$};\n"
        "\\node[draw, circle, minimum size=20pt] (L2) at (2.0,0.4) {$%s$};\n"
        "\\node[draw, circle, minimum size=20pt] (R1) at (2.8,0.4) {$%s$};\n"
        "\\node[draw, circle, minimum size=20pt] (R2) at (4.4,0.4) {$?$};\n"
        "\\draw[line width=1pt] (R)--(L) (R)--(Ri) (L)--(L1) (L)--(L2) (Ri)--(R1) (Ri)--(R2);\n"
        "\\node at (2.4,1.6) {$\\times$};\n"
        "\\node at (1.2,0.4) {$\\times$};\n"
        "\\node at (3.6,0.4) {$\\times$};\n"
        "\\end{tikzpicture}\n"
        "\\end{center}"
    ) % (n, left_br, p1, p2, p3)
    noidungcauhoi = (
        "Tìm các số còn thiếu (thay cho dấu $?$) trong hai sơ đồ phân tích số $%s$ ra thừa số nguyên tố dưới đây:\n"
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Sơ đồ cột:\n"
        "\\begin{center}\n"
        "$\\begin{array}{r|l}\n"
        "%s & %s \\\\\n"
        "? & %s \\\\\n"
        "%s & ? \\\\\n"
        "? & %s \\\\\n"
        "1 & \n"
        "\\end{array}$\n"
        "\\end{center}\n"
        "\\item Sơ đồ cây:\n%s\n"
        "\\end{enumEX}"
        % (n, n, p1, p2, q2, p4, tikz_tree)
    )
    loigiai = (
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Ở sơ đồ cột:\\\\\n"
        "- $%s : %s = %s$ nên số ở dòng $2$ cột trái là $%s$.\\\\\n"
        "- Vì $%s : %s = %s$ (và $%s : %s = 1$) nên số còn thiếu ở cột phải là $%s$, số ở dòng $4$ cột trái là $%s$.\n"
        "\\item Ở sơ đồ cây của số $%s$:\\\\\n"
        "- Vì $%s = %s \\cdot %s$ nên dấu $?$ ở tầng giữa bên phải là $%s$.\\\\\n"
        "- Vì $%s = %s \\cdot %s$ nên dấu $?$ ở dưới cùng bên phải là $%s$.\n"
        "\\end{enumEX}"
        % (n, p1, q1, q1, q2, p3, q3, q3, p4, p3, q3, n, n, left_br, right_br, right_br, right_br, p3, p4, p4)
    )
    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
