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

def bt_dang11_p4_b3_c2_ds6(self):
    # Style BT 2.27: Find x <= M so (100 - x) div 4, and (18 + 90 + x) div 9, and check prime/composite
    m_lim = random.choice([20, 22, 24])
    x_a = [x for x in range(m_lim + 1) if (100 - x) % 4 == 0]
    x_b = [x for x in range(m_lim + 1) if (108 + x) % 9 == 0]

    noidungcauhoi = (
        "Tìm các số tự nhiên $x$ không vượt quá $%s$ sao cho:\n"
        "\\begin{enumEX}[a)]{1}\n"
        "\\item $100 - x$ chia hết cho $4$.\n"
        "\\item $18 + 90 + x$ chia hết cho $9$.\n"
        "\\item Trong các giá trị $x$ khác $0$ vừa tìm được ở câu a) và câu b), chỉ ra các hợp số và phân tích hợp số lớn nhất ra thừa số nguyên tố.\n"
        "\\end{enumEX}"
        % (m_lim)
    )
    all_nz = sorted(set([v for v in (x_a + x_b) if v > 0]))
    max_v = max(all_nz)
    # Prime factorize max_v cleanly
    temp = max_v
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
    fac_max = " \\cdot ".join([("%s^{%s}" % (k, v) if v > 1 else str(k)) for k, v in sorted(cnt.items())])

    loigiai = (
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Vì $100 \\vdots 4$ nên $(100 - x) \\vdots 4$ khi $x \\vdots 4$. Với $x \\le %s$, ta được $x \\in \\{%s\\}$.\n"
        "\\item Vì $18 \\vdots 9$ và $90 \\vdots 9$ nên $(18 + 90 + x) \\vdots 9$ khi $x \\vdots 9$. Với $x \\le %s$, ta được $x \\in \\{%s\\}$.\n"
        "\\item Tất cả các giá trị $x$ khác $0$ tìm được gồm $%s$ đều chia hết cho $4$ hoặc $9$ nên đều là hợp số.\\\\\n"
        "Hợp số lớn nhất là $%s$, phân tích ra thừa số nguyên tố được $%s = %s$.\n"
        "\\end{enumEX}"
        % (m_lim, "; ".join(str(v) for v in x_a), m_lim, "; ".join(str(v) for v in x_b), "; ".join(str(v) for v in all_nz), max_v, max_v, fac_max)
    )
    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
