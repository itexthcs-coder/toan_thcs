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
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTreeWidget, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational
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
from PyQt5.QtWidgets import QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox
from decimal import Decimal, ROUND_HALF_UP

def fmt_num(val):
    if isinstance(val, int):
        return str(val)
    if float(val).is_integer():
        return str(int(round(float(val))))
    s = ('%g' % round(float(val), 6)).replace('.', ',')
    return s

def bt_dang20_p3_b3_c6_ds7(self):
    # Dạng 20: Ứng dụng Xây dựng - Khối lượng ba thanh thép đồng chất
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        while True:
            r1, r2, r3 = random.choice([(2, 3, 5), (3, 4, 5), (2, 5, 8), (3, 5, 7), (4, 5, 6), (2, 3, 7)])
            k = random.randint(8, 30)
            tong_m = k * (r1 + r2 + r3)
            ans = k * r1
            ans_str = str(ans)
            if len(ans_str) <= 4:
                break

        noidungcauhoi = ('''Ba thanh thép đặc đồng chất có cùng chiều dài, diện tích mặt cắt ngang tỉ lệ thuận với $%s$; $%s$; $%s$ như bảng mô tả dưới đây:\\\\
\\begin{center}
\\begin{tabular}{|l|c|c|c|}
\\hline
\\textbf{Thanh thép} & Thanh 1 & Thanh 2 & Thanh 3 \\\\
\\hline
\\textbf{Tỉ lệ diện tích mặt cắt} & $%s$ & $%s$ & $%s$ \\\\
\\hline
\\textbf{Khối lượng (kg)} & $m_1$ & $m_2$ & $m_3$ \\\\
\\hline
\\end{tabular}
\\end{center}
Biết tổng khối lượng của cả ba thanh thép là $%s\\text{ kg}$. Tính khối lượng của thanh thép nhẹ nhất (đơn vị: kg).'''
                         % (r1, r2, r3, r1, r2, r3, tong_m))

        loigiai = ('''Vì ba thanh thép đặc đồng chất và có cùng chiều dài nên thể tích của mỗi thanh tỉ lệ thuận với diện tích mặt cắt ngang của nó. Mặt khác, khối lượng của vật đồng chất tỉ lệ thuận với thể tích của nó.\\\\
Do đó, khối lượng $m_1, m_2, m_3$ ($\\text{kg}$) của ba thanh thép tỉ lệ thuận với $%s; %s; %s$, tức là:\\\\
$\\dfrac{m_1}{%s} = \\dfrac{m_2}{%s} = \\dfrac{m_3}{%s}$.\\\\
Theo đề bài, tổng khối lượng của cả ba thanh thép là $%s\\text{ kg}$ nên $m_1 + m_2 + m_3 = %s$.\\\\
Áp dụng tính chất của dãy tỉ số bằng nhau, ta có:\\\\
$\\dfrac{m_1}{%s} = \\dfrac{m_2}{%s} = \\dfrac{m_3}{%s} = \\dfrac{m_1 + m_2 + m_3}{%s + %s + %s} = \\dfrac{%s}{%s} = %s$.\\\\
Suy ra khối lượng của thanh thép nhẹ nhất là: $m_1 = %s \\cdot %s = %s$ ($\\text{kg}$).'''
                   % (r1, r2, r3,
                      r1, r2, r3,
                      tong_m, tong_m,
                      r1, r2, r3, r1, r2, r3, tong_m, r1+r2+r3, k,
                      k, r1, ans_str))

        dapan = '\n\\shortans[0]{$%s$}\n' % ans_str

    # Xuất câu trắc nghiệm trả lời ngắn
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{\n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
