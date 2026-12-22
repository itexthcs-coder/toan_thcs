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

def bt_dang18_p4_b3_c5_ds8(self):
    def fmt_vn(val):
        s = str(val)
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')

    def fmt_int_sp(val):
        s = str(val)
        parts = []
        while len(s) > 3:
            parts.append(s[-3:])
            s = s[:-3]
        parts.append(s)
        return '\\,'.join(reversed(parts))

    # Dạng 18: Đánh giá sự thay đổi hình dạng biểu đồ đoạn thẳng khi thay đổi đơn vị đo lường
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        y0 = random.choice([2021, 2022])
        yrs = [y0, y0 + 1, y0 + 2, y0 + 3]

        scale_choices = [
            (200, Decimal('0.5'), Decimal('0.2')),
            (200, Decimal('0.8'), Decimal('0.2')),
            (250, Decimal('0.5'), Decimal('0.25')),
            (250, Decimal('1.0'), Decimal('0.25')),
        ]

        valid_pairs = []
        for s1_n, s2_t, s1_t in scale_choices:
            for cand_k3 in [160, 180, 200, 220, 240]:
                if (cand_k3 * 10 * 10) % s1_n == 0 and (Decimal(cand_k3) * Decimal(10)) % (s2_t * Decimal(1000)) == 0:
                    valid_pairs.append((s1_n, s2_t, s1_t, cand_k3))
        s1_nghin, s2_trieu, s1_trieu, k3 = random.choice(valid_pairs)
        k0 = random.choice(range(100, k3 - 30, 5))
        k1 = random.choice(range(k0 + 10, k3 - 15, 5))
        k2 = random.choice(range(k1 + 10, k3, 5))
        ks = [k0, k1, k2, k3]
        h1 = Decimal(k3 * 10) / Decimal(s1_nghin)
        h2 = (Decimal(k3) / Decimal(100)) / s2_trieu
        ratio = (s2_trieu * Decimal(1000)) / Decimal(s1_nghin)

        tons = [k * 10000 for k in ks]
        tr = [Decimal(k) / Decimal(100) for k in ks]
        nghin3 = k3 * 10

        noidungcauhoi = ('Một công ty vận tải biển thống kê khối lượng hàng hóa thông qua cảng trong $4$ năm: Năm $%s$ đạt $%s$ tấn; Năm $%s$ đạt $%s$ tấn; Năm $%s$ đạt $%s$ tấn; Năm $%s$ đạt $%s$ tấn.\\\\' % (
            yrs[0], fmt_int_sp(tons[0]),
            yrs[1], fmt_int_sp(tons[1]),
            yrs[2], fmt_int_sp(tons[2]),
            yrs[3], fmt_int_sp(tons[3])
        ) +
            'a) Hãy quy đổi các số liệu trên sang đơn vị triệu tấn và lập bảng thống kê tương ứng.\\\\' +
            'b) Nếu vẽ hai biểu đồ đoạn thẳng có cùng độ rộng trên trục ngang: Biểu đồ $1$ dùng đơn vị nghìn tấn với trục đứng chia mỗi $1\\text{ cm}$ ứng với $%s$ nghìn tấn; Biểu đồ $2$ dùng đơn vị triệu tấn với trục đứng chia mỗi $1\\text{ cm}$ ứng với $%s$ triệu tấn. Hãy so sánh độ cao của điểm biểu diễn năm $%s$ trên hai biểu đồ và giải thích vì sao độ dốc của đường biểu diễn ở Biểu đồ $1$ lại lớn hơn Biểu đồ $2$.' % (
                s1_nghin, fmt_vn(s2_trieu), yrs[3]
            ))

        loigiai = ('\\begin{enumEX}[a)]{1}\n' +
                   '\\item Quy đổi sang đơn vị triệu tấn ($1$ triệu tấn $= 1\\,000\\,000$ tấn):\\\\' +
                   '- Năm $%s$: $%s$ triệu tấn; Năm $%s$: $%s$ triệu tấn; Năm $%s$: $%s$ triệu tấn; Năm $%s$: $%s$ triệu tấn.\\\\' % (
                       yrs[0], fmt_vn(tr[0]), yrs[1], fmt_vn(tr[1]),
                       yrs[2], fmt_vn(tr[2]), yrs[3], fmt_vn(tr[3])
                   ) +
                   'Bảng thống kê:\\\\' +
                   '\\begin{center}\n' +
                   '\\begin{tabular}{|l|c|c|c|c|}\n' +
                   '\\hline\n' +
                   '\\textbf{Năm} & $%s$ & $%s$ & $%s$ & $%s$ \\\\ \\hline\n' % (yrs[0], yrs[1], yrs[2], yrs[3]) +
                   '\\textbf{Khối lượng (triệu tấn)} & $%s$ & $%s$ & $%s$ & $%s$ \\\\ \\hline\n' % (fmt_vn(tr[0]), fmt_vn(tr[1]), fmt_vn(tr[2]), fmt_vn(tr[3])) +
                   '\\end{tabular}\n' +
                   '\\end{center}\n' +
                   '\\item Đổi $%s$ tấn $= %s$ nghìn tấn $= %s$ triệu tấn.\\\\' % (fmt_int_sp(tons[3]), fmt_int_sp(nghin3), fmt_vn(tr[3])) +
                   '- Trên Biểu đồ $1$, độ cao của điểm biểu diễn năm $%s$ là: $\\dfrac{%s}{%s} = %s\\text{ (cm)}$.\\\\' % (yrs[3], fmt_int_sp(nghin3), s1_nghin, fmt_vn(h1)) +
                   '- Trên Biểu đồ $2$, độ cao của điểm biểu diễn năm $%s$ là: $\\dfrac{%s}{%s} = %s\\text{ (cm)}$.\\\\' % (yrs[3], fmt_vn(tr[3]), fmt_vn(s2_trieu), fmt_vn(h2)) +
                   'Vậy độ cao điểm biểu diễn năm $%s$ trên Biểu đồ $1$ gấp $\\dfrac{%s}{%s} = %s$ lần trên Biểu đồ $2$. Đường biểu diễn ở Biểu đồ $1$ có độ dốc lớn hơn vì tỉ lệ chia khoảng trên trục đứng của Biểu đồ $1$ ($1\\text{ cm}$ ứng với $%s$ triệu tấn) được phóng to gấp $%s$ lần so với Biểu đồ $2$ ($1\\text{ cm}$ ứng với $%s$ triệu tấn) trong khi độ rộng trục ngang giữ nguyên.\n' % (
                       yrs[3], fmt_vn(h1), fmt_vn(h2), fmt_vn(ratio),
                       fmt_vn(s1_trieu), fmt_vn(ratio), fmt_vn(s2_trieu)
                   ) +
                   '\\end{enumEX}'
                   )

    # Xuất câu tự luận
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
