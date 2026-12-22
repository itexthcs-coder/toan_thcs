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
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea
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
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from mpl_toolkits.mplot3d import Axes3D


def bt_dang8_p4_b2_c7_ds9(self):
    def fmt_vn(val):
        return str(val).replace('.', ',')

    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        lop = random.choice(['9A', '9B', '9C', '9D', '9E', '9G'])
        n = random.choice([32, 35, 36, 40, 45])
        while True:
            m6 = random.randint(2, 6)
            m7 = random.randint(5, 11)
            m8 = random.randint(8, 15)
            m9 = random.randint(4, 10)
            m10 = n - m6 - m7 - m8 - m9
            if 2 <= m10 <= 7:
                break

        f6 = fmt_vn((Decimal(m6 * 100) / Decimal(n)).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP))
        f7 = fmt_vn((Decimal(m7 * 100) / Decimal(n)).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP))
        f8 = fmt_vn((Decimal(m8 * 100) / Decimal(n)).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP))
        f9 = fmt_vn((Decimal(m9 * 100) / Decimal(n)).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP))
        f10 = fmt_vn((Decimal(m10 * 100) / Decimal(n)).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP))

        m_ge8 = m8 + m9 + m10
        pct_ge8 = fmt_vn((Decimal(m_ge8 * 100) / Decimal(n)).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP))

        ys = [round(m / 4.0, 2) for m in (m6, m7, m8, m9, m10)]

        hinh_dt = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\draw[line width=1pt, ->] (0,0) -- (6.0,0) node[right] {Điểm};\n'
            '\\draw[line width=1pt, ->] (0,0) -- (0,4.1) node[above] {Số học sinh};\n'
            '\\foreach \\y/\\lbl in {1/4, 2/8, 3/12} {\n'
            '    \\draw[line width=1pt, dashed] (0,\\y) -- (5.5,\\y);\n'
            '    \\node[left] at (0,\\y) {$\\lbl$};\n'
            '}\n'
            '\\foreach \\x/\\lbl in {1/6, 2/7, 3/8, 4/9, 5/10} {\n'
            '    \\node[below] at (\\x,0) {$\\lbl$};\n'
            '}\n'
            '\\draw[line width=1pt] (1,%s) -- (2,%s) -- (3,%s) -- (4,%s) -- (5,%s);\n'
            '\\fill (1,%s) circle (1pt) node[above left] {$%s$};\n'
            '\\fill (2,%s) circle (1pt) node[above left] {$%s$};\n'
            '\\fill (3,%s) circle (1pt) node[above] {$%s$};\n'
            '\\fill (4,%s) circle (1pt) node[above right] {$%s$};\n'
            '\\fill (5,%s) circle (1pt) node[above right] {$%s$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}' % (
                ys[0], ys[1], ys[2], ys[3], ys[4],
                ys[0], m6, ys[1], m7, ys[2], m8, ys[3], m9, ys[4], m10
            )
        )

        noidungcauhoi = (
            'Biểu đồ tần số dạng đoạn thẳng dưới đây ghi lại điểm kiểm tra $15$ phút môn Tiếng Anh của $%s$ học sinh lớp %s:%s'
            'a) Lập bảng tần số tương đối của dãy điểm số trên (làm tròn các kết quả đến hàng phần mười).\\\\ '
            'b) Tính tỉ lệ học sinh đạt điểm từ $8$ trở lên (làm tròn đến hàng phần mười).' % (n, lop, hinh_dt)
        )

        loigiai = (
            '\\begin{enumEX}[a)]{1}\n'
            '\\item Cỡ mẫu $n = %s$. Tần số tương đối các mức điểm $6; 7; 8; 9; 10$ làm tròn đến hàng phần mười lần lượt là: $%s\\%%; %s\\%%; %s\\%%; %s\\%%; %s\\%%$.\\\\ '
            '\\begin{center}\n'
            '\\begin{tabular}{|l|c|c|c|c|c|}\n'
            '\\hline\n'
            'Điểm & $6$ & $7$ & $8$ & $9$ & $10$ \\\\ \n'
            '\\hline\n'
            'Tần số tương đối & $%s\\%%$ & $%s\\%%$ & $%s\\%%$ & $%s\\%%$ & $%s\\%%$ \\\\ \n'
            '\\hline\n'
            '\\end{tabular}\n'
            '\\end{center}\n'
            '\\item Số học sinh đạt điểm từ $8$ trở lên là: $%s + %s + %s = %s$ (em).\\\\ '
            'Tỉ lệ học sinh đạt điểm từ $8$ trở lên là: $\\dfrac{%s}{%s} \\cdot 100\\%% \\approx %s\\%%$.\n'
            '\\end{enumEX}' % (
                n, f6, f7, f8, f9, f10,
                f6, f7, f8, f9, f10,
                m8, m9, m10, m_ge8,
                m_ge8, n, pct_ge8
            )
        )
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) +
               '\\loigiai{ \n' +
               str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
