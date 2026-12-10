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

def bt_dang19_p3_b3_c7_ds7(self):
    # Dạng 19: Bài toán thực tế Cước viễn thông - Tìm số phút gọi để hai gói cước bằng nhau
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        configs = [
            (50, Decimal('0.8'), 95, Decimal('0.5'), 150),
            (40, Decimal('0.9'), 100, Decimal('0.6'), 200),
            (60, Decimal('0.7'), 110, Decimal('0.5'), 250),
            (30, Decimal('0.8'), 84, Decimal('0.5'), 180),
            (45, Decimal('0.9'), 105, Decimal('0.4'), 120),
        ]
        f_a, r_a, f_b, r_b, x_ans = random.choice(configs)
        diff_r = r_a - r_b
        diff_f = f_b - f_a
        
        str_ra = str(r_a).replace('.', ',')
        str_rb = str(r_b).replace('.', ',')
        str_dr = str(diff_r).replace('.', ',')
        
        tabular_str = (
            '\\begin{center}\n'
            '\\begin{tabular}{|c|c|c|}\n'
            '\\hline\n'
            '\\textbf{Tên gói cước} & \\textbf{Phí thuê bao cố định (nghìn đồng/tháng)} & \\textbf{Giá cước gọi (nghìn đồng/phút)} \\\\ \\hline\n'
            'Gói cước A & $%s$ & $%s$ \\\\ \\hline\n'
            'Gói cước B & $%s$ & $%s$ \\\\ \\hline\n'
            '\\end{tabular}\n'
            '\\end{center}\n'
        ) % (f_a, str_ra, f_b, str_rb)
        
        noidungcauhoi = ('''Một nhà mạng cung cấp hai gói cước di động trả sau theo tháng cho khách hàng gọi nội mạng $x$ phút với bảng giá như sau:
%s
Gọi $T_A(x)$ và $T_B(x)$ lần lượt là đa thức biểu thị tổng số tiền cước phải trả (nghìn đồng) của gói A và gói B trong một tháng. Hỏi khách hàng phải gọi bao nhiêu phút trong tháng thì số tiền phải trả ở hai gói cước là như nhau (tức là nghiệm của đa thức $T_A(x) - T_B(x)$)?'''
                         % tabular_str)
        
        loigiai = ('''Khi khách hàng gọi $x$ phút trong tháng:\\\\
- Đa thức biểu thị tổng số tiền cước gói A là: $T_A(x) = %sx + %s$ (nghìn đồng).\\\\
- Đa thức biểu thị tổng số tiền cước gói B là: $T_B(x) = %sx + %s$ (nghìn đồng).\\\\
Đa thức hiệu số tiền giữa hai gói cước là:\\\\
$T_A(x) - T_B(x) = (%sx + %s) - (%sx + %s) = (%s - %s)x + (%s - %s) = %sx - %s$.\\\\
Số tiền phải trả ở hai gói cước bằng nhau khi $T_A(x) - T_B(x) = 0$:\\\\
$%sx - %s = 0 \\Leftrightarrow %sx = %s \\Leftrightarrow x = %s : %s = %s$.\\\\
Vậy khách hàng phải gọi $%s$ phút trong tháng thì cước phí hai gói bằng nhau.'''
                   % (str_ra, f_a, str_rb, f_b,
                      str_ra, f_a, str_rb, f_b, str_ra, str_rb, f_a, f_b, str_dr, diff_f,
                      str_dr, diff_f, str_dr, diff_f, diff_f, str_dr, x_ans, x_ans))
        
        dapan = '\\shortans[0]{$%s$}\n' % str(x_ans)

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
