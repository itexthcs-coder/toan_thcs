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

def get_divs(n):
    return [i for i in range(1, n + 1) if n % i == 0]

def prime_factors_dict(n):
    d = {}
    p = 2
    temp = n
    while p * p <= temp:
        while temp % p == 0:
            d[p] = d.get(p, 0) + 1
            temp //= p
        p += 1
    if temp > 1:
        d[temp] = d.get(temp, 0) + 1
    return d

def fmt_pf(d):
    parts = []
    for p in sorted(d.keys()):
        e = d[p]
        if e == 1:
            parts.append(str(p))
        else:
            parts.append("%s^{%s}" % (p, e))
    return " \\cdot ".join(parts)

def col_steps(n):
    steps = []
    temp = n
    p = 2
    while p * p <= temp:
        while temp % p == 0:
            steps.append((temp, p))
            temp //= p
        p += 1
    if temp > 1:
        steps.append((temp, temp))
    return steps

def bt_dang17_p4_b4_c2_ds6(self):
    g = random.choice([8, 12, 16, 18, 24])
    k1, k2 = random.choice([(3, 4), (4, 5), (5, 7), (3, 7)])
    bs, dd = g * k1, g * k2
    divs = get_divs(g)
    gt2 = [x for x in divs if x > 2]
    rows = []
    for x in gt2:
        rows.append("$%s$ & $%s$ & $%s$" % (x, bs // x, dd // x))
    t_rows = " \\\\\n\\hline\n".join(rows)
    noidungcauhoi = (
        "Một bệnh viện cử $%s$ bác sĩ và $%s$ điều dưỡng chia đều về các tổ công tác hỗ trợ y tế địa phương sao cho số bác sĩ ở mỗi tổ bằng nhau và số điều dưỡng ở mỗi tổ cũng bằng nhau.\n"
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Có thể chia được nhiều nhất thành bao nhiêu tổ công tác? Khi đó mỗi tổ có bao nhiêu bác sĩ và bao nhiêu điều dưỡng?\n"
        "\\item Nếu yêu cầu chia thành nhiều hơn $2$ tổ công tác, hãy lập bảng thống kê tất cả các phương án chia tổ khả thi.\n"
        "\\end{enumEX}"
        % (bs, dd)
    )
    loigiai = (
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Gọi số tổ công tác là $x$ ($x \\in \\mathbb{N}^*$). Để chia đều cả bác sĩ và điều dưỡng thì $x \\in \\text{ƯC}(%s, %s)$.\\\\"
        "Số tổ nhiều nhất có thể chia được là $\\text{ƯCLN}(%s, %s) = %s$ (tổ).\\\\"
        "Khi chia thành $%s$ tổ, mỗi tổ có $%s : %s = %s$ bác sĩ và $%s : %s = %s$ điều dưỡng.\n"
        "\\item Vì $\\text{ƯC}(%s, %s) = \\text{Ư}(%s) = \\{%s\\}$ nên với điều kiện $x > 2$ ta có $x \\in \\{%s\\}$.\\\\"
        "Bảng các phương án chia tổ:\n"
        "\\begin{center}\n"
        "\\begin{tabular}{|c|c|c|}\n"
        "\\hline\n"
        "Số tổ ($x$) & Số bác sĩ / tổ & Số điều dưỡng / tổ \\\\\n"
        "\\hline\n"
        "%s \\\\\n"
        "\\hline\n"
        "\\end{tabular}\n"
        "\\end{center}\n"
        "\\end{enumEX}"
        % (bs, dd, bs, dd, g, g, bs, g, k1, dd, g, k2,
           bs, dd, g, "; ".join(str(x) for x in divs), "; ".join(str(x) for x in gt2), t_rows)
    )

    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
