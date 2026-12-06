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

def bt_dang16_p1_b2_c3_hh7(self):
    # Dạng 16: Kiểm tra tính song song của hai đường thẳng khi số đo góc đồng vị/so le trong khác nhau (Hình 3.20a)
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        alpha = random.choice([75, 78, 80, 82, 85, 86])
        d_tren, d_duoi, d_cat = random.choice([
            ('d', 'c', 'u'),
            ('a', 'b', 'm'),
            ('x', 'y', 't')
        ])
        
        hinh_ve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (H) at (1.8,2.2);\n'
            '\\coordinate (K) at (1.8,0.6);\n'
            '\\draw[line width=1pt] (-0.2,2.2) node[left] {$%s$} -- (3.8,2.2);\n'
            '\\draw[line width=1pt] (-0.2,0.9) node[left] {$%s$} -- (3.8,0.3);\n'
            '\\draw[line width=1pt] (1.8,-0.3)--(1.8,3.1) node[above] {$%s$};\n'
            '\\draw[line width=1pt] (1.8,2.0)--(2.0,2.0)--(2.0,2.2);\n'
            '\\node at (1.35,0.95) {$%s^\\circ$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        ) % (d_tren, d_duoi, d_cat, alpha)
        
        du = ['$%s$ và $%s$ không song song với nhau vì có cặp góc đồng vị không bằng nhau ($90^\\circ \\neq %s^\\circ$)' % (d_tren, d_duoi, alpha)]
        da = random.choice(du)
        
        s = [
            '$%s // %s$ vì cùng cắt đường thẳng $%s$' % (d_tren, d_duoi, d_cat),
            '$%s // %s$ vì có một góc vuông $90^\\circ$' % (d_tren, d_duoi),
            '$%s \\perp %s$ vì $90^\\circ - %s^\\circ = %s^\\circ$' % (d_tren, d_duoi, alpha, 90 - alpha),
            '$%s // %s$ vì tổng hai góc bằng $%s^\\circ$' % (d_tren, d_duoi, 90 + alpha)
        ]
        das1 = random.choice(s); s.remove(das1)
        das2 = random.choice(s); s.remove(das2)
        das3 = random.choice(s)
        
        noidungcauhoi = (
            '''Quan sát hình vẽ dưới đây, đường thẳng $%s$ cắt hai đường thẳng phân biệt $%s$ và $%s$ lần lượt tạo thành góc vuông $90^\\circ$ và góc có số đo $%s^\\circ$. Kết luận nào sau đây là đúng?\\
%s'''
        ) % (d_cat, d_tren, d_duoi, alpha, hinh_ve)
        
        da_d = ('\\True ' + str(da))
        da_s1 = str(das1)
        da_s2 = str(das2)
        da_s3 = str(das3)
        
        list_1 = [da_d, da_s1, da_s2, da_s3]
        random.shuffle(list_1)
        
        loigiai = (
            '''Trên hình vẽ, đường thẳng $%s$ vuông góc với đường thẳng $%s$ nên các góc tạo bởi $%s$ và $%s$ đều bằng $90^\\circ$.\\
Do đó góc đồng vị với góc $%s^\\circ$ (tạo bởi $%s$ và $%s$) có số đo bằng $90^\\circ$.\\
Vì $90^\\circ \\neq %s^\\circ$ nên cặp góc đồng vị này không bằng nhau (dẫn đến cặp góc so le trong cũng không bằng nhau).\\
Vậy hai đường thẳng $%s$ và $%s$ không song song với nhau (chúng sẽ cắt nhau nếu kéo dài về phía bên phải).'''
        ) % (d_cat, d_tren, d_cat, d_tren, alpha, d_cat, d_duoi, alpha, d_tren, d_duoi)

    # Xuất câu trắc nghiệm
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
