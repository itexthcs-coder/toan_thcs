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

def bt_dang19_p4_b1_c7_ds7(self):
    # Dạng 19: Ứng dụng thực tế - Tính điểm xét tuyển có hệ số
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        d_toan = random.choice([7.5, 8.0, 8.25, 8.5, 8.75, 9.0])
        d_van = random.choice([7.25, 7.5, 7.75, 8.0, 8.25])
        d_anh = random.choice([8.0, 8.5, 9.0, 9.25, 9.5])
        u_val = random.choice([0, 0.5, 1.0])
        
        tong_diem = 2 * d_toan + 2 * d_van + d_anh + u_val
        diem_chuan = tong_diem - 0.5 if random.choice([True, False]) else tong_diem + 0.5
        
        str_toan = fmt_num(d_toan)
        str_van = fmt_num(d_van)
        str_anh = fmt_num(d_anh)
        str_u = fmt_num(u_val)
        str_tong = fmt_num(tong_diem)
        str_chuan = fmt_num(diem_chuan)
        
        ket_luan = 'trúng tuyển' if tong_diem >= diem_chuan else 'không trúng tuyển'
        dau_ss = '\\ge' if tong_diem >= diem_chuan else '<'
        
        tab_str = ('\\begin{center}\n'
                   '\\begin{tabular}{|c|c|c|c|}\n'
                   '\\hline\n'
                   '\\textbf{Môn thi / Mục} & \\textbf{Toán} & \\textbf{Ngữ văn} & \\textbf{Tiếng Anh} \\\\ \n'
                   '\\hline\n'
                   '\\textbf{Hệ số} & $2$ & $2$ & $1$ \\\\ \n'
                   '\\hline\n'
                   '\\end{tabular}\n'
                   '\\end{center}')
                   
        noidungcauhoi = ('Trong kỳ thi tuyển sinh vào lớp $10$, điểm xét tuyển của thí sinh được tính theo bảng hệ số các môn thi dưới đây và cộng thêm điểm ưu tiên $u$ (nếu có):%s'
                         'a) Viết biểu thức đại số biểu thị tổng điểm xét tuyển của một thí sinh có điểm Toán là $x$, điểm Ngữ văn là $y$, điểm Tiếng Anh là $z$ và điểm ưu tiên là $u$.\\\\ '
                         'b) Bạn An đạt $%s$ điểm Toán; $%s$ điểm Ngữ văn; $%s$ điểm Tiếng Anh và điểm ưu tiên $u = %s$. Hỏi bạn An có trúng tuyển vào trường không, biết điểm chuẩn của trường là $%s$ điểm?'
                         % (tab_str, str_toan, str_van, str_anh, str_u, str_chuan))
                         
        loigiai = ('\\begin{enumEX}[a)]{1}\n'
                   '\\item Vì môn Toán hệ số $2$, môn Ngữ văn hệ số $2$, môn Tiếng Anh hệ số $1$ và cộng thêm điểm ưu tiên $u$ nên biểu thức đại số biểu thị tổng điểm xét tuyển là:\\\\ '
                   '$Đ = 2x + 2y + z + u$.\n'
                   '\\item Thay $x = %s$; $y = %s$; $z = %s$ và $u = %s$ vào biểu thức $Đ = 2x + 2y + z + u$, ta được:\\\\ '
                   '$Đ = 2 \\cdot %s + 2 \\cdot %s + %s + %s = %s + %s + %s + %s = %s$ (điểm).\\\\ '
                   'Vì $%s %s %s$ nên bạn An %s vào trường.\n'
                   '\\end{enumEX}'
                   % (str_toan, str_van, str_anh, str_u,
                      str_toan, str_van, str_anh, str_u,
                      fmt_num(2 * d_toan), fmt_num(2 * d_van), str_anh, str_u, str_tong,
                      str_tong, dau_ss, str_chuan, ket_luan))
                      
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '\n}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
