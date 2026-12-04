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


def bt_dang12_p3_b1_c1_ds7(self):
    # Khai báo biến
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        ti_le_nghin = random.choice([20, 25, 40, 50])
        ti_le_full = ti_le_nghin * 1000
        kc_cm = random.choice([3.6, 4.2, 4.8, 5.4, 6.4])
        
        kc_thuc_cm = int(round(kc_cm * ti_le_full))
        kc_thuc_km = round(kc_thuc_cm / 100000, 2)
        
        if kc_thuc_km == int(kc_thuc_km):
            kq_str = str(int(kc_thuc_km))
        else:
            kq_str = str(kc_thuc_km).replace('.', ',')
            
        kc_cm_str = str(kc_cm).replace('.', ',')
        ti_le_latex = f"{ti_le_nghin}\\,000"
        kc_thuc_cm_latex = f"{kc_thuc_cm:,}".replace(',', '\\,')
        
        # Câu hỏi
        noidungcauhoi = ('''Trên một bản đồ địa hình có tỉ lệ $1 : %s$, khoảng cách giữa hai trạm kiểm lâm $A$ và $B$ đo được là $%s\\text{ cm}$ như hình minh họa dưới đây:\\\\
\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (A) at (0,0);
\\coordinate (B) at (4.5,0);
\\draw[line width=1pt] (A)--(B);
\\draw[line width=1pt] (0,0.15)--(0,-0.15) (4.5,0.15)--(4.5,-0.15);
\\fill (A) circle (1pt) node[below] {Trạm $A$};
\\fill (B) circle (1pt) node[below] {Trạm $B$};
\\node[above] at (2.25,0.1) {$%s\\text{ cm}$ (Tỉ lệ $1:%s$)};
\\end{tikzpicture}
\\end{center}
Khoảng cách thực tế giữa hai trạm kiểm lâm đó là bao nhiêu ki-lô-mét?'''
                         % (ti_le_latex, kc_cm_str, kc_cm_str, ti_le_latex))
        
        # Đáp án
        dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))
        
        # Nội dung lời giải
        loigiai = ('''Vì bản đồ có tỉ lệ $1 : %s$ nên khoảng cách thực tế gấp $%s$ lần khoảng cách trên bản đồ.\\\\
Khoảng cách thực tế giữa hai trạm kiểm lâm tính theo xăng-ti-mét là:\\\\
$%s \\cdot %s = %s$ (cm).\\\\
Đổi $%s\\text{ cm} = %s\\text{ km}$ (do $1\\text{ km} = 100\\,000\\text{ cm}$).\\\\
Vậy khoảng cách thực tế giữa hai trạm kiểm lâm là $%s\\text{ km}$.'''
                   % (ti_le_latex, ti_le_latex,
                      kc_cm_str, ti_le_latex, kc_thuc_cm_latex,
                      kc_thuc_cm_latex, kq_str, kq_str))
    
    # Xuất câu hỏi với đáp án
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
