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
    sign = "-" if n < 0 else ""
    s = str(abs(n))
    res = []
    while len(s) > 3:
        res.append(s[-3:])
        s = s[:-3]
    res.append(s)
    return sign + '\\,'.join(reversed(res))

def bt_dang17_p4_b1_c3_ds6(self):
    d_vinh = random.choice([45, 50, 65])
    d_tau = random.choice([120, 180, 240])
    d_ca = random.choice([1800, 2500])
    h_may = random.choice([9500, 10000])
    tikz = (
        "\\begin{center}\n"
        "\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
        "\\draw[->, line width=1pt] (0,-2.3)--(0,2.3);\n"
        "\\draw[line width=1pt, dashed] (-1.8,0)--(2.5,0);\n"
        "\\fill (0,0) circle (1.5pt) node[right=4pt] {$0\\text{ m}$ (Mực nước biển)};\n"
        "\\fill (0,1.6) circle (1.8pt) node[left=4pt] {Máy bay};\n"
        "\\fill (0,-0.8) circle (1.8pt) node[left=4pt] {Đáy vịnh};\n"
        "\\fill (0,-1.7) circle (1.8pt) node[left=4pt] {Tàu ngầm};\n"
        "\\end{tikzpicture}\n"
        "\\end{center}\n"
    )
    noidungcauhoi = (
        "Quy ước độ cao của mực nước biển là $0\\text{ m}$ (minh họa như hình vẽ).\n" + tikz +
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Dùng số nguyên âm hoặc dương để diễn tả lại độ cao của: đáy vịnh sâu $%s\\text{ m}$ dưới mực nước biển; tàu ngầm lặn sâu $%s\\text{ m}$ dưới mực nước biển; máy bay bay cao $%s\\text{ m}$ trên mực nước biển.\n"
        "\\item Hãy diễn tả lại bằng câu không dùng số âm cho thông tin: \"Cá voi xanh có thể lặn được $-%s\\text{ m}$\" và tính khoảng cách theo phương thẳng đứng giữa máy bay và đáy vịnh.\n"
        "\\end{enumEX}"
        % (d_vinh, d_tau, fmt_int_space(h_may), fmt_int_space(d_ca))
    )
    loigiai = (
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Diễn tả bằng số nguyên so với mực nước biển:\\\\"
        "- Đáy vịnh có độ cao là $-%s\\text{ m}$.\\\\"
        "- Tàu ngầm có độ cao là $-%s\\text{ m}$.\\\\"
        "- Máy bay có độ cao là $+%s\\text{ m}$ (hay $%s\\text{ m}$).\n"
        "\\item Câu không dùng số âm: \"Cá voi xanh có thể lặn xuống độ sâu $%s\\text{ m}$ dưới mực nước biển\".\\\\"
        "Khoảng cách theo phương thẳng đứng giữa máy bay và đáy vịnh là $%s + %s = %s\\text{ m}$.\n"
        "\\end{enumEX}"
        % (d_vinh, d_tau, fmt_int_space(h_may), fmt_int_space(h_may),
           fmt_int_space(d_ca), fmt_int_space(h_may), d_vinh, fmt_int_space(h_may + d_vinh))
    )

    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
