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

def bt_dang20_p1_b1_c1_ds7(self):
    # Dạng 20: Ứng dụng thực tế - Tính toán và đánh giá sức khỏe qua bảng tiêu chuẩn WHtR
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        ten = random.choice(['Minh', 'Hùng', 'Nam', 'Tuấn', 'Hoàng'])
        case = random.choice([
            (175, 84, '0,48', 'Tốt', [
                'Gầy (vì $\\text{WHtR} = 0,42$)',
                'Hơi béo (vì $\\text{WHtR} = 0,54$)',
                'Thừa cân (vì $\\text{WHtR} = 0,58$)'
            ]),
            (180, 108, '0,6', 'Thừa cân', [
                'Tốt (vì $\\text{WHtR} = 0,5$)',
                'Hơi béo (vì $\\text{WHtR} = 0,55$)',
                'Béo phì (vì $\\text{WHtR} = 0,65$)'
            ]),
            (160, 70, '0,4375', 'Tốt', [
                'Gầy (vì $\\text{WHtR} = 0,41$)',
                'Hơi béo (vì $\\text{WHtR} = 0,53$)',
                'Thừa cân (vì $\\text{WHtR} = 0,6$)'
            ]),
            (170, 68, '0,4', 'Gầy', [
                'Tốt (vì $\\text{WHtR} = 0,45$)',
                'Hơi béo (vì $\\text{WHtR} = 0,54$)',
                'Thừa cân (vì $\\text{WHtR} = 0,6$)'
            ]),
            (160, 88, '0,55', 'Hơi béo', [
                'Tốt (vì $\\text{WHtR} = 0,48$)',
                'Thừa cân (vì $\\text{WHtR} = 0,6$)',
                'Béo phì (vì $\\text{WHtR} = 0,65$)'
            ])
        ])
        cc, vb, whtr_str, muc_dung, nhieu_list = case

        bang_whtr = (
            '\\begin{center}\n'
            '\\begin{tabular}{|l|l|}\n'
            '\\hline\n'
            '\\textbf{Gầy} & Chỉ số WHtR nhỏ hơn hoặc bằng $0,42$ \\\\\n'
            '\\hline\n'
            '\\textbf{Tốt} & Chỉ số WHtR lớn hơn $0,42$ và nhỏ hơn hoặc bằng $0,52$ \\\\\n'
            '\\hline\n'
            '\\textbf{Hơi béo} & Chỉ số WHtR lớn hơn $0,52$ và nhỏ hơn hoặc bằng $0,57$ \\\\\n'
            '\\hline\n'
            '\\textbf{Thừa cân} & Chỉ số WHtR lớn hơn $0,57$ và nhỏ hơn hoặc bằng $0,63$ \\\\\n'
            '\\hline\n'
            '\\textbf{Béo phì} & Chỉ số WHtR lớn hơn $0,63$ \\\\\n'
            '\\hline\n'
            '\\end{tabular}\n'
            '\\end{center}'
        )

        da = '%s (vì $\\text{WHtR} = %s$)' % (muc_dung, whtr_str)
        s = list(nhieu_list)
        das1 = random.choice(s)
        s.remove(das1)
        das2 = random.choice(s)
        s.remove(das2)
        das3 = random.choice(s)

        noidungcauhoi = ('Anh %s cao $%s\\text{ cm}$ và có số đo vòng bụng là $%s\\text{ cm}$. Dựa vào bảng phân loại nguy cơ thừa cân, béo phì của nam giới trưởng thành theo chỉ số WHtR dưới đây:%sTình trạng của anh %s thuộc mức nào?' % (ten, cc, vb, bang_whtr, ten))

        da_d = ('\\True ' + str(da))
        da_s1 = str(das1)
        da_s2 = str(das2)
        da_s3 = str(das3)

        list_1 = [da_d, da_s1, da_s2, da_s3]
        random.shuffle(list_1)

        loigiai = ('Chỉ số WHtR của anh %s là:\\\\$$\\text{WHtR} = \\frac{%s}{%s} = %s$$\\\\Đối chiếu với bảng phân loại chỉ số WHtR, giá trị $%s$ thuộc mức \\textbf{%s}.' % (
            ten, vb, cc, whtr_str, whtr_str, muc_dung
        ))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\choice \n' +
               '{' + str(list_1[1]) + '}\n' +
               '{' + str(list_1[2]) + '}\n' +
               '{' + str(list_1[3]) + '}\n' +
               '{' + str(list_1[0]) + '}\n' +
               '\\loigiai{' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
