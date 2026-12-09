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
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from mpl_toolkits.mplot3d import Axes3D  # Cần cho 3D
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

def bt_dang20_p3_b2_c6_ds7(self):
    # Dạng 20: Bài toán phân bổ tài nguyên / diện tích canh tác có phần diện tích không đổi
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        bo_dt = [
            (3, 4, 5, Decimal('0.25'), Decimal('0.5')),
            (2, 3, 5, Decimal('0.25'), Decimal('0.5')),
            (1, 2, 3, Decimal('0.25'), Decimal('0.5')),
            (3, 5, 7, Decimal('0.15'), Decimal('0.75'))
        ]
        a, b, c, k_dec, dt_phu_dec = random.choice(bo_dt)
        dt_cay_dec = k_dec * (a + b + c)
        tong_dt_dec = dt_cay_dec + dt_phu_dec
        cam_dec = k_dec * a

        def fmt_dec(d):
            if d == d.to_integral_value():
                return str(int(d))
            return str(d.normalize()).replace('.', ',')

        tong_dt_str = fmt_dec(tong_dt_dec)
        dt_phu_str = fmt_dec(dt_phu_dec)
        dt_cay_str = fmt_dec(dt_cay_dec)
        k_str = fmt_dec(k_dec)
        kq_str = fmt_dec(cam_dec)

        bang_minh_hoa = """\\begin{center}
\\begin{tabular}{|c|c|c|c|}
\\hline
Loại cây ăn quả & Cam & Bưởi & Xoài \\\\
\\hline
Tỉ lệ diện tích & $%s$ & $%s$ & $%s$ \\\\
\\hline
Diện tích ($\\text{ha}$) & $x$ & $y$ & $z$ \\\\
\\hline
\\end{tabular}
\\end{center}""" % (a, b, c)

        noidungcauhoi = ("""Một trang trại có tổng diện tích $%s\\text{ ha}$. Người ta dành $%s\\text{ ha}$ để làm đường đi và khu chế biến, phần diện tích còn lại chia để trồng ba loại cây ăn quả: cam, bưởi, xoài theo tỉ lệ $%s : %s : %s$. Tính diện tích trồng cây cam của trang trại đó (đơn vị: $\\text{ha}$).\\\\
%s"""
                         % (tong_dt_str, dt_phu_str, a, b, c, bang_minh_hoa))

        dapan = '\\shortans[0]{$%s$}\n' % kq_str

        loigiai = ("""Diện tích đất dùng để trồng ba loại cây ăn quả là: $%s - %s = %s\\text{ (ha)}$.\\\\
Gọi diện tích trồng cây cam, cây bưởi và cây xoài lần lượt là $x, y, z$ ($\\text{ha}$, $x, y, z > 0$).\\\\
Ta có $x + y + z = %s$ và $\\frac{x}{%s} = \\frac{y}{%s} = \\frac{z}{%s}$.\\\\
Áp dụng tính chất của dãy tỉ số bằng nhau, ta có:\\\\
$\\frac{x}{%s} = \\frac{y}{%s} = \\frac{z}{%s} = \\frac{x + y + z}{%s + %s + %s} = \\frac{%s}{%s} = %s$.\\\\
Suy ra $x = %s \\cdot %s = %s\\text{ (ha)}$.\\\\
Vậy diện tích trồng cây cam của trang trại đó là $%s\\text{ ha}$."""
                   % (tong_dt_str, dt_phu_str, dt_cay_str,
                      dt_cay_str, a, b, c,
                      a, b, c, a, b, c, dt_cay_str, a + b + c, k_str,
                      k_str, a, kq_str, kq_str))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
