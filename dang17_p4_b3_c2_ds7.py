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

def bt_dang17_p4_b3_c2_ds7(self):
    # Dạng 17: Ứng dụng giá trị tuyệt đối để kiểm tra sai số kĩ thuật trong sản xuất cơ khí
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        d0_num = random.choice([254, 305, 402, 508])
        d0 = Decimal(d0_num) / Decimal(10)
        tol = Decimal('0.02')
        
        # Tạo 4 mẫu: 2 đạt, 2 không đạt
        offsets = [Decimal('0.018'), Decimal('-0.025'), Decimal('0.021'), Decimal('-0.020')]
        random.shuffle(offsets)
        
        d_vals = [d0 + off for off in offsets]
        
        def fmt_d(dec_val):
            s = str(dec_val)
            if '.' in s:
                s = s.rstrip('0').rstrip('.')
            return s.replace('.', ',')
            
        d0_str = fmt_d(d0)
        d_strs = [fmt_d(v) for v in d_vals]
        
        table_code = ('''\\begin{center}
\\begin{tabular}{|c|c|c|c|c|}
\\hline
\\textbf{Mẫu sản phẩm} & Mẫu 1 & Mẫu 2 & Mẫu 3 & Mẫu 4 \\\\
\\hline
\\textbf{Đường kính đo được (mm)} & $%s$ & $%s$ & $%s$ & $%s$ \\\\
\\hline
\\end{tabular}
\\end{center}''' % (d_strs[0], d_strs[1], d_strs[2], d_strs[3]))
        
        steps = []
        dat_list = []
        for idx, (val, off) in enumerate(zip(d_vals, offsets), start=1):
            abs_off = abs(off)
            val_s = fmt_d(val)
            off_s = fmt_d(off)
            abs_s = fmt_d(abs_off)
            if abs_off <= tol:
                status = "Đạt chuẩn (vì $%s \\le 0,02$)" % abs_s
                dat_list.append("Mẫu %s" % idx)
            else:
                status = "Không đạt chuẩn (vì $%s > 0,02$)" % abs_s
            steps.append("- Mẫu %s: $|%s - %s| = |%s| = %s\\text{ (mm)} \\Rightarrow$ %s." % (idx, val_s, d0_str, off_s, abs_s, status))
            
        steps_str = "\\\\n".join(steps)
        dat_str = ", ".join(dat_list)
        
        noidungcauhoi = ('''Một nhà máy sản xuất trục pit-tông quy định đường kính chuẩn của sản phẩm là $d_0 = %s\\text{ mm}$. Một sản phẩm được coi là đạt chuẩn nếu sai lệch tuyệt đối giữa đường kính thực tế $d$ và đường kính chuẩn không vượt quá $0,02\\text{ mm}$ (tức là $|d - d_0| \\le 0,02$). Kết quả kiểm tra $4$ trục pit-tông được ghi lại trong bảng sau:
%s
Bằng cách tính giá trị tuyệt đối, hãy cho biết những mẫu sản phẩm nào đạt chuẩn?'''
                         % (d0_str, table_code))
                         
        loigiai = ('''Ta tính sai lệch tuyệt đối $|d - d_0| = |d - %s|$ cho từng mẫu sản phẩm:\\\\
%s\\\\
Vậy các sản phẩm đạt chuẩn kĩ thuật là: %s.'''
                   % (d0_str, steps_str, dat_str))
                   
    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' +
               str(noidungcauhoi) +
               '\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
