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

def bt_dang4_p1_b4_c4_hh7(self):
    # Dạng 4: Nhận biết điều kiện cho trường hợp cạnh huyền - góc nhọn
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        bo_tam_giac = random.choice([
            ("ABC", "A", "BC", "B", "C", "AB", "AC", "DEF", "D", "EF", "E", "F", "DE", "DF"),
            ("MNP", "M", "NP", "N", "P", "MN", "MP", "HIK", "H", "IK", "I", "K", "HI", "HK")
        ])
        tg1, v1, ch1, gn1_1, gn1_2, cgv1_1, cgv1_2, tg2, v2, ch2, gn2_1, gn2_2, cgv2_1, cgv2_2 = bo_tam_giac
        
        chon_goc = random.choice([0, 1])
        if chon_goc == 0:
            da_text = "$\\widehat{%s} = \\widehat{%s}$" % (gn1_1, gn2_1)
            sai_goc = "$\\widehat{%s} = \\widehat{%s}$" % (gn1_1, gn2_2)
        else:
            da_text = "$\\widehat{%s} = \\widehat{%s}$" % (gn1_2, gn2_2)
            sai_goc = "$\\widehat{%s} = \\widehat{%s}$" % (gn1_2, gn2_1)
            
        s_pool = [
            "$%s = %s$" % (cgv1_1, cgv2_1),
            "$%s = %s$" % (cgv1_2, cgv2_2),
            "$\\widehat{%s} = \\widehat{%s}$" % (v1, v2),
            sai_goc
        ]
        das = random.sample(s_pool, 3)
        
        du = [da_text]
        da = random.choice(du)
        
        tikz_code = ('''\\begin{center}
        \\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
        \\coordinate (%s) at (0,0);
        \\coordinate (%s) at (0,2);
        \\coordinate (%s) at (3,0);
        \\draw[line width=1pt] (%s)--(%s)--(%s)--cycle;
        \\draw[line width=1pt] (0,0.25)--(0.25,0.25)--(0.25,0);
        \\fill (%s) circle (1pt) node[below left] {$%s$};
        \\fill (%s) circle (1pt) node[above left] {$%s$};
        \\fill (%s) circle (1pt) node[below right] {$%s$};
        
        \\coordinate (%s) at (4.5,0);
        \\coordinate (%s) at (4.5,2);
        \\coordinate (%s) at (7.5,0);
        \\draw[line width=1pt] (%s)--(%s)--(%s)--cycle;
        \\draw[line width=1pt] (4.5,0.25)--(4.75,0.25)--(4.75,0);
        \\fill (%s) circle (1pt) node[below left] {$%s$};
        \\fill (%s) circle (1pt) node[above left] {$%s$};
        \\fill (%s) circle (1pt) node[below right] {$%s$};
        \\end{tikzpicture}
        \\end{center}''' % (
            v1, gn1_1, gn1_2, v1, gn1_1, gn1_2, v1, v1, gn1_1, gn1_1, gn1_2, gn1_2,
            v2, gn2_1, gn2_2, v2, gn2_1, gn2_2, v2, v2, gn2_1, gn2_1, gn2_2, gn2_2
        ))
        
        noidungcauhoi = ('''Cho $\\Delta %s$ vuông tại $%s$ và $\\Delta %s$ vuông tại $%s$ có cạnh huyền $%s = %s$ (như hình vẽ). Cần thêm điều kiện nào sau đây để $\\Delta %s = \\Delta %s$ theo trường hợp cạnh huyền -- góc nhọn? %s'''
                         % (tg1, v1, tg2, v2, ch1, ch2, tg1, tg2, tikz_code))
        
        da_d = ('\\True ' + str(da))
        da_s1 = str(das[0])
        da_s2 = str(das[1])
        da_s3 = str(das[2])
        
        list_1 = [da_d, da_s1, da_s2, da_s3]
        random.shuffle(list_1)
        
        loigiai = ('''Xét $\\Delta %s$ vuông tại $%s$ và $\\Delta %s$ vuông tại $%s$, ta đã có cạnh huyền $%s = %s$. \\*
        Để hai tam giác vuông này bằng nhau theo trường hợp cạnh huyền -- góc nhọn, ta cần thêm một cặp góc nhọn tương ứng bằng nhau là %s.'''
                   % (tg1, v1, tg2, v2, ch1, ch2, da))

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
