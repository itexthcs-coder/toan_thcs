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

def bt_dang20_p4_b3_c2_ds6(self):
    # Rectangular garden with prime-factored area S (e.g. 60, 72, 84, 90 m^2), length > width >= 4
    S = random.choice([60, 72, 84, 90])
    # Prime factorization of S
    temp = S
    pf = []
    d = 2
    while d * d <= temp:
        while temp % d == 0:
            pf.append(d)
            temp //= d
        d += 1
    if temp > 1:
        pf.append(temp)
    from collections import Counter
    cnt = Counter(pf)
    fac_S = " \\cdot ".join([("%s^{%s}" % (k, v) if v > 1 else str(k)) for k, v in sorted(cnt.items())])
    valid_pairs = [(S // w, w) for w in range(4, S) if S % w == 0 and (S // w) > w]

    tikz = (
        "\\begin{center}\n"
        "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
        "\\coordinate (A) at (0,0);\n"
        "\\coordinate (B) at (4.5,0);\n"
        "\\coordinate (C) at (4.5,2.2);\n"
        "\\coordinate (D) at (0,2.2);\n"
        "\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;\n"
        "\\fill (A) circle (1pt) node[below left] {$A$};\n"
        "\\fill (B) circle (1pt) node[below right] {$B$};\n"
        "\\fill (C) circle (1pt) node[above right] {$C$};\n"
        "\\fill (D) circle (1pt) node[above left] {$D$};\n"
        "\\node at (2.25,1.1) {$S = %s\\text{ m}^2$};\n"
        "\\node[below] at (2.25,0) {Chiều dài $a$ (m)};\n"
        "\\node[left] at (0,1.1) {Chiều rộng $b$ (m)};\n"
        "\\end{tikzpicture}\n"
        "\\end{center}"
    ) % (S)

    noidungcauhoi = (
        "Người ta thiết kế một vườn hoa hình chữ nhật $ABCD$ có diện tích bằng $%s$ $\\text{m}^2$ như hình minh họa:\n%s\n"
        "Biết chiều dài $a$ và chiều rộng $b$ (tính bằng mét) đều là các số tự nhiên, chiều dài lớn hơn chiều rộng và chiều rộng không nhỏ hơn $4$ m.\n"
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Phân tích số $%s$ ra thừa số nguyên tố rồi viết tất cả các ước của $%s$.\n"
        "\\item Tìm tất cả các cặp kích thước $(a; b)$ khả dĩ cho vườn hoa trên.\n"
        "\\end{enumEX}"
        % (S, tikz, S, S)
    )
    divs = [d for d in range(1, S + 1) if S % d == 0]
    loigiai = (
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Phân tích ra thừa số nguyên tố: $%s = %s$.\\\\\n"
        "Tập hợp các ước của $%s$ là $\\text{Ư}(%s) = \\{%s\\}$.\n"
        "\\item Vì $a \\cdot b = %s$, $a > b \\ge 4$ và $a, b \\in \\mathbb{N}$ nên $b$ phải là ước của $%s$ thỏa mãn $b \\ge 4$ và $b < a$:\\\\\n"
        "%s\\\\\n"
        "Vậy các cặp kích thước $(a; b)$ thỏa mãn là: %s.\n"
        "\\end{enumEX}"
        % (
            S, fac_S, S, S, "; ".join(str(x) for x in divs),
            S, S,
            "\\\\\n".join(["- Với $b = %s$ m thì $a = %s : %s = %s$ m (thỏa mãn $%s > %s$)." % (p[1], S, p[1], p[0], p[0], p[1]) for p in valid_pairs]),
            "; ".join(["$(%s\\text{ m}; %s\\text{ m})$" % (p[0], p[1]) for p in valid_pairs])
        )
    )
    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
