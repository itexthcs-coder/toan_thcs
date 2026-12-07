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

def bt_dang10_p3_b3_c4_hh7(self):
    # Dạng 10: Vận dụng tính chất góc ngoài tam giác, phân giác và c.g.c
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        goc_A = random.choice([60, 70, 80])
        goc_B = random.choice([40, 50, 60])
        goc_ACx = goc_A + goc_B
        goc_ACy = goc_ACx // 2
        goc_DAB = goc_A + goc_ACy
        goc_ADB = (180 - goc_DAB) // 2
        kq_str = str(goc_ADB)
        
        tikz_hinh = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (B) at (0,0);\n'
            '\\coordinate (C) at (2.5,0);\n'
            '\\coordinate (A) at (1.5,2.2);\n'
            '\\coordinate (D) at (3.8,2.2);\n'
            '\\draw[line width=1pt] (B)--(4.5,0) node[below] {$x$};\n'
            '\\draw[line width=1pt] (B)--(A)--(C)--(4.5,3.3) node[above] {$y$};\n'
            '\\draw[line width=1pt] (A)--(D)--(B);\n'
            '\\fill (A) circle (1pt) node[above] {$A$};\n'
            '\\fill (B) circle (1pt) node[below left] {$B$};\n'
            '\\fill (C) circle (1pt) node[below] {$C$};\n'
            '\\fill (D) circle (1pt) node[above right] {$D$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )
        
        noidungcauhoi = (
            '''Cho $\\triangle ABC$ có $\\widehat{A} = %s^\\circ$, $\\widehat{B} = %s^\\circ$. Vẽ tia $Cx$ là tia đối của tia $CB$. Gọi $Cy$ là tia phân giác của $\\widehat{ACx}$. Trên tia $Cy$ lấy điểm $D$ sao cho $CD = CA$. Biết $AD = AB$, tính số đo góc $\\widehat{ADB}$ (theo đơn vị độ).%s'''
            % (goc_A, goc_B, tikz_hinh)
        )
        
        loigiai = (
            '''Vì $\\widehat{ACx}$ là góc ngoài tại đỉnh $C$ của $\\triangle ABC$ nên:\\\\
            $\\widehat{ACx} = \\widehat{A} + \\widehat{B} = %s^\\circ + %s^\\circ = %s^\\circ$.\\\\
            Vì $Cy$ là tia phân giác của $\\widehat{ACx}$ nên $\\widehat{ACD} = \\widehat{ACx} : 2 = %s^\\circ : 2 = %s^\\circ$.\\\\
            Xét $\\triangle ACD$ và $\\triangle DCA$ có $CD = CA$, $\\widehat{ACD} = \\widehat{DCA}$, $CA = CD$ nên $\\triangle ACD = \\triangle DCA$ (c.g.c), suy ra $\\widehat{CAD} = \\widehat{CDA} = (180^\\circ - %s^\\circ) : 2 = %s^\\circ$.\\\\
            Do đó $\\widehat{DAB} = \\widehat{BAC} + \\widehat{CAD} = %s^\\circ + %s^\\circ = %s^\\circ$.\\\\
            Xét $\\triangle ABD$ và $\\triangle ADB$ có $AD = AB$, $\\widehat{DAB} = \\widehat{BAD}$, $AB = AD$ nên $\\triangle ABD = \\triangle ADB$ (c.g.c), suy ra $\\widehat{ADB} = \\widehat{ABD}$.\\\\
            Vậy $\\widehat{ADB} = (180^\\circ - %s^\\circ) : 2 = %s^\\circ$.'''
            % (goc_A, goc_B, goc_ACx, goc_ACx, goc_ACy, goc_ACy, goc_ACy, goc_A, goc_ACy, goc_DAB, goc_DAB, kq_str)
        )
        
        dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
