# -*- coding: utf-8 -*-
"""
Created on Wed Dec 18 17:27:56 2024

@author: Pham Ngoc Chien
"""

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

def bt_dang19_p4_b3_c2_ds7(self):
    # Dạng 19: Ứng dụng số vô tỉ pi và so sánh số thực trong tính toán vật liệu hình tròn
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        R_num = random.choice([22, 24, 25, 26, 28])
        R_dec = Decimal(R_num) / Decimal(10)
        two_R = Decimal('2') * R_dec
        lower_bound = two_R * Decimal('3.14')
        L_int = int(lower_bound)
        
        def fmt_d(dec_val):
            s = str(dec_val)
            if '.' in s:
                s = s.rstrip('0').rstrip('.')
            return s.replace('.', ',')
            
        R_s = fmt_d(R_dec)
        two_R_s = fmt_d(two_R)
        lb_s = fmt_d(lower_bound)
        
        tikz_code = ('''\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (O) at (0,0);
\\coordinate (A) at (1.5,0);
\\draw[line width=1pt] (O) circle (1.5cm);
\\draw[line width=1pt] (O)--(A) node[midway, above] {$R = %s\\text{ m}$};
\\fill (O) circle (1pt) node[left] {$O$};
\\fill (A) circle (1pt);
\\end{tikzpicture}
\\end{center}''' % (R_s))
        
        noidungcauhoi = ('''Bác An có một cuộn lưới thép dài $%s\\text{ m}$ và dự định dùng để rào kín xung quanh một bồn hoa hình tròn có bán kính $R = %s\\text{ m}$ (minh họa như hình vẽ). Biết chu vi hình tròn được tính theo công thức $C = 2\\pi R$, trong đó $\\pi = 3,14159265...$ là một số vô tỉ. Bằng cách so sánh số thực, hãy cho biết cuộn lưới thép của bác An có đủ để rào kín xung quanh bồn hoa hay không?
%s'''
                         % (L_int, R_s, tikz_code))
                         
        loigiai = ('''Chu vi của bồn hoa hình tròn có bán kính $R = %s\\text{ m}$ là:\\\\
$$C = 2 \\cdot \\pi \\cdot %s = %s\\pi\\text{ (m)}.$$
Vì $\\pi = 3,14159265... > 3,14$ nên nhân cả hai vế của bất đẳng thức với số dương $%s$, ta được:\\\\
$$C = %s\\pi > %s \\cdot 3,14 = %s\\text{ (m)}.$$
Mặt khác, ta thấy $%s > %s$ nên theo tính chất bắc cầu ta suy ra $C > %s\\text{ (m)}$.\\\\
Vì chu vi bồn hoa lớn hơn chiều dài cuộn lưới thép ($%s\\text{ m}$) nên cuộn lưới thép của bác An không đủ để rào kín xung quanh bồn hoa.'''
                   % (R_s, R_s, two_R_s, two_R_s, two_R_s, two_R_s, lb_s,
                      lb_s, L_int, L_int, L_int))
                      
    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' +
               str(noidungcauhoi) +
               '\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
