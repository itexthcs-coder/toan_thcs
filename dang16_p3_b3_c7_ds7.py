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

def bt_dang16_p3_b3_c7_ds7(self):
    # Dạng 16: Bài toán thực tế Sản xuất - Lợi nhuận và Điểm hòa vốn L(x) = R(x) - C(x)
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        # Chọn chi phí biến đổi c_var, giá bán p_sell (đơn vị triệu đồng), chi phí cố định F
        choices_cfg = [
            (Decimal('0.05'), Decimal('0.13'), 12), # 12 / 0.08 = 150
            (Decimal('0.06'), Decimal('0.14'), 16), # 16 / 0.08 = 200
            (Decimal('0.04'), Decimal('0.10'), 15), # 15 / 0.06 = 250
            (Decimal('0.08'), Decimal('0.18'), 18), # 18 / 0.10 = 180
            (Decimal('0.07'), Decimal('0.12'), 14), # 14 / 0.05 = 280
        ]
        c_var, p_sell, f_cost = random.choice(choices_cfg)
        diff_p = p_sell - c_var
        kq = int(Decimal(f_cost) / diff_p)
        
        str_cvar = str(c_var).replace('.', ',')
        str_psell = str(p_sell).replace('.', ',')
        str_diff = str(diff_p).replace('.', ',')
        
        tabular_str = (
            '\\begin{center}\n'
            '\\begin{tabular}{|l|c|}\n'
            '\\hline\n'
            '\\textbf{Khoản mục tài chính} & \\textbf{Giá trị (triệu đồng)} \\\\ \\hline\n'
            'Chi phí cố định ban đầu & $%s$ \\\\ \\hline\n'
            'Chi phí nguyên liệu cho $1$ sản phẩm & $%s$ \\\\ \\hline\n'
            'Giá bán ra thị trường của $1$ sản phẩm & $%s$ \\\\ \\hline\n'
            '\\end{tabular}\n'
            '\\end{center}\n'
        ) % (f_cost, str_cvar, str_psell)
        
        noidungcauhoi = ('''Một xưởng thủ công mỹ nghệ có các thông số chi phí và doanh thu được thống kê trong bảng sau:
%s
Gọi $C(x)$ là đa thức biểu thị tổng chi phí và $R(x)$ là đa thức biểu thị doanh thu khi xưởng sản xuất và bán hết $x$ sản phẩm (đơn vị: triệu đồng). Tìm nghiệm của đa thức lợi nhuận $L(x) = R(x) - C(x)$ (đây là số sản phẩm cần bán để xưởng hòa vốn).'''
                         % tabular_str)
        
        loigiai = ('''Khi xưởng sản xuất và bán hết $x$ sản phẩm:\\\\
- Đa thức biểu thị tổng chi phí là: $C(x) = %sx + %s$ (triệu đồng).\\\\
- Đa thức biểu thị tổng doanh thu là: $R(x) = %sx$ (triệu đồng).\\\\
Đa thức biểu thị lợi nhuận thu được là hiệu của doanh thu và tổng chi phí:\\\\
$L(x) = R(x) - C(x) = %sx - (%sx + %s) = (%s - %s)x - %s = %sx - %s$.\\\\
Để tìm nghiệm của đa thức lợi nhuận $L(x)$, ta cho $L(x) = 0$:\\\\
$%sx - %s = 0 \\Leftrightarrow %sx = %s \\Leftrightarrow x = %s : %s = %s$.\\\\
Vậy nghiệm của đa thức $L(x)$ là $x = %s$ (xưởng cần bán $%s$ sản phẩm để hòa vốn).'''
                   % (str_cvar, f_cost, str_psell,
                      str_psell, str_cvar, f_cost, str_psell, str_cvar, f_cost, str_diff, f_cost,
                      str_diff, f_cost, str_diff, f_cost, f_cost, str_diff, kq,
                      kq, kq))
        
        dapan = '\\shortans[0]{$%s$}\n' % str(kq)

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
