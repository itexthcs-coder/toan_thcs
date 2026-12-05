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

def bt_dang20_p4_b3_c2_ds7(self):
    # Dạng 20: Ứng dụng số thập phân vô hạn tuần hoàn trong chia tỉ lệ tài chính và đối chiếu thực tế
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        # Chọn tổng lợi nhuận M triệu đồng chia cho 3 người sao cho M/3 có phần thập phân là ,(6)
        M = random.choice([20, 23, 26, 29, 32, 35])
        nguyen = M // 3
        total_vnd = M * 1000000
        each_vnd_int = total_vnd // 3
        each_vnd_round = ((each_vnd_int + 500) // 1000) * 1000
        sum_transferred = each_vnd_round * 3
        diff_vnd = sum_transferred - total_vnd
        
        def fmt_int(n):
            return "{:,}".format(n).replace(",", "\\,")
            
        total_vnd_s = fmt_int(total_vnd)
        each_vnd_int_s = fmt_int(each_vnd_int)
        each_vnd_round_s = fmt_int(each_vnd_round)
        sum_transferred_s = fmt_int(sum_transferred)
        diff_vnd_s = fmt_int(diff_vnd)
        
        table_code = ('''\\begin{center}
\\begin{tabular}{|c|c|c|c|}
\\hline
\\textbf{Thành viên góp vốn} & Hùng & Dũng & Mạnh \\\\
\\hline
\\textbf{Tỉ lệ chia lợi nhuận} & $\\frac{1}{3}$ & $\\frac{1}{3}$ & $\\frac{1}{3}$ \\\\
\\hline
\\end{tabular}
\\end{center}''')
        
        noidungcauhoi = ('''Ba bạn Hùng, Dũng, Mạnh cùng góp vốn kinh doanh và thu được khoản lợi nhuận là $%s$ triệu đồng. Theo thỏa thuận trong bảng sau, lợi nhuận được chia đều cho $3$ người:
%s
a) Viết số tiền mỗi bạn nhận được (đơn vị triệu đồng) dưới dạng số thập phân vô hạn tuần hoàn.\\\\
b) Nếu quy đổi ra đơn vị đồng và làm tròn đến hàng nghìn đồng để chuyển khoản ngân hàng, tổng số tiền thực tế chuyển cho cả ba bạn chênh lệch bao nhiêu đồng so với $%s$ đồng ban đầu?'''
                         % (M, table_code, total_vnd_s))
                         
        loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Số tiền lợi nhuận mỗi bạn nhận được (tính theo đơn vị triệu đồng) là:\\\\
$$\\frac{%s}{3} = %s,(6)\\text{ (triệu đồng)}.$$
\\item Quy đổi tổng lợi nhuận ra đơn vị đồng: $%s\\text{ triệu đồng} = %s\\text{ đồng}$.\\\\
Số tiền chính xác mỗi bạn được chia là:\\\\
$$\\frac{%s}{3} = %s,(6)\\text{ (đồng)}.$$
Làm tròn số $%s,(6)$ đến hàng nghìn đồng, ta được số tiền chuyển khoản cho mỗi bạn là $%s\\text{ đồng}$.\\\\
Tổng số tiền thực tế đã chuyển khoản cho cả ba bạn là:\\\\
$$%s \\cdot 3 = %s\\text{ (đồng)}.$$
So với số tiền lợi nhuận $%s\\text{ đồng}$ ban đầu, tổng số tiền chuyển khoản thực tế chênh lệch (dư ra) là:\\\\
$$%s - %s = %s\\text{ (đồng)}.$$
\\end{enumEX}'''
                   % (M, nguyen,
                      M, total_vnd_s,
                      total_vnd_s, each_vnd_int_s,
                      each_vnd_int_s, each_vnd_round_s,
                      each_vnd_round_s, sum_transferred_s,
                      total_vnd_s, sum_transferred_s, total_vnd_s, diff_vnd_s))
                      
    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' +
               str(noidungcauhoi) +
               '\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
