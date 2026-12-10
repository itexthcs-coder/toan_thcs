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
    if isinstance(val, float):
        if val.is_integer():
            return str(int(val))
        return str(round(val, 6)).replace('.', ',')
    if isinstance(val, Decimal):
        s = str(val)
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')
    return str(val).replace('.', ',')

def bt_dang16_p4_b1_c7_ds7(self):
    # Dạng 16: Ứng dụng thực tế - Cước taxi theo bậc lũy tiến
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        p1 = random.choice([12, 14, 15, 16, 18])
        p2 = random.choice([10, 11, 12, 13])
        km = random.choice([12.5, 14.5, 15.5, 16.5, 18.5, 20.5])
        
        km_rem = km - 1
        cost_rem = p2 * km_rem
        total_cost = p1 + cost_rem
        
        str_km = fmt_num(km)
        str_km_rem = fmt_num(km_rem)
        str_cost_rem = fmt_num(cost_rem)
        str_total = fmt_num(total_cost)
        
        tab_str = ('\\begin{center}\n'
                   '\\begin{tabular}{|l|c|}\n'
                   '\\hline\n'
                   '\\textbf{Cự li di chuyển} & \\textbf{Đơn giá (nghìn đồng)} \\\\ \n'
                   '\\hline\n'
                   'Giá mở cửa ($1\\text{ km}$ đầu tiên) & $%s$ \\\\ \n'
                   '\\hline\n'
                   'Từ kilômét thứ $2$ trở đi (mỗi kilômét) & $%s$ \\\\ \n'
                   '\\hline\n'
                   '\\end{tabular}\n'
                   '\\end{center}' % (p1, p2))
                   
        noidungcauhoi = ('Một hãng taxi niêm yết bảng giá cước di chuyển như sau:%s'
                         'a) Viết biểu thức đại số biểu thị tổng số tiền (đơn vị: nghìn đồng) mà hành khách phải trả khi đi quãng đường dài $x\\text{ km}$ (với $x > 1$).\\\\ '
                         'b) Một khách hàng đi quãng đường dài $%s\\text{ km}$ thì phải trả tất cả bao nhiêu nghìn đồng?'
                         % (tab_str, str_km))
                         
        loigiai = ('\\begin{enumEX}[a)]{1}\n'
                   '\\item Quãng đường hành khách đi từ kilômét thứ $2$ trở đi là: $x - 1\\text{ (km)}$.\\\\ '
                   'Số tiền phải trả cho quãng đường từ kilômét thứ $2$ trở đi là: $%s(x - 1)$ (nghìn đồng).\\\\ '
                   'Vậy biểu thức đại số biểu thị tổng số tiền hành khách phải trả là: $T = %s + %s(x - 1)$ (nghìn đồng).\n'
                   '\\item Thay $x = %s$ vào biểu thức $T = %s + %s(x - 1)$, ta được:\\\\ '
                   '$T = %s + %s \\cdot (%s - 1) = %s + %s \\cdot %s = %s + %s = %s$ (nghìn đồng).\\\\ '
                   'Vậy khách hàng đó phải trả tất cả $%s$ nghìn đồng.\n'
                   '\\end{enumEX}'
                   % (p2, p1, p2,
                      str_km, p1, p2,
                      p1, p2, str_km, p1, p2, str_km_rem, p1, str_cost_rem, str_total, str_total))
                      
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '\n}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
