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

def bt_dang13_p4_b2_c2_ds6(self):
    d1 = random.randint(2, 7)
    d2 = random.randint(1, 8)
    b = random.randint(120, 350)
    # Find digits x, y so S = \overline{d1 x d2 y} + b is divisible by 5 and 9!
    # Wait: let y be units digit of \overline{d1 x d2 y}: S units digit = (y + b%10)%10 in {0, 5}
    rem_b10 = b % 10
    y_cands = sorted(set([(0 - rem_b10) % 10, (5 - rem_b10) % 10]))
    # Compute x for each y_c
    sol_lines = []
    pairs = []
    for yc in y_cands:
        rem_part = (d1 + d2 + yc + b) % 9
        if rem_part == 0:
            xs = [0, 9]
        else:
            xs = [9 - rem_part]
        for xv in xs:
            pairs.append((xv, yc))
        sol_lines.append(
            "- Trường hợp $y = %s$: tổng chữ số của $\\overline{%sx%s%s}$ là $%s + x$; số $%s$ chia $9$ dư $%s$. "
            "Suy ra $(%s + x) \\vdots 9 \\Rightarrow x \\in \\{%s\\}$."
            % (yc, d1, d2, yc, d1 + d2 + yc, b, b % 9, (d1 + d2 + yc + b) % 9, "; ".join(str(v) for v in xs))
        )

    noidungcauhoi = (
        "Cho tổng $S = \\overline{%sx%sy} + %s$ (với $x, y$ là các chữ số).\n"
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Tìm các chữ số $y$ có thể có để $S$ chia hết cho $5$.\n"
        "\\item Tìm tất cả các cặp chữ số $(x; y)$ để $S$ chia hết cho cả $5$ và $9$.\n"
        "\\end{enumEX}"
        % (d1, d2, b)
    )
    pairs_str = "; ".join(["(%s; %s)" % (p[0], p[1]) for p in pairs])
    loigiai = (
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Chữ số tận cùng của $%s$ là $%s$. Để $S$ chia hết cho $5$ thì $(y + %s)$ phải có chữ số tận cùng là $0$ hoặc $5$.\\\\\n"
        "Thử $y$ từ $0$ đến $9$, ta tìm được $y \\in \\{%s\\}$.\n"
        "\\item Với mỗi giá trị $y$ tìm được, ta xét điều kiện $S \\vdots 9$ (tức tổng chữ số của $\\overline{%sx%sy}$ cộng với $%s$ chia hết cho $9$):\\\\\n"
        "%s\\\\\n"
        "Vậy các cặp chữ số $(x; y)$ thỏa mãn là: %s.\n"
        "\\end{enumEX}"
        % (b, rem_b10, rem_b10, "; ".join(str(v) for v in y_cands), d1, d2, b, "\\\\\n".join(sol_lines), pairs_str)
    )
    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
