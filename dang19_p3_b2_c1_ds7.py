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



def bt_dang19_p3_b2_c1_ds7(self):
    # Dạng 19: Bài toán thực tế - Chuyển động ngược chiều của hai xe
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        while True:
            mau_ti_so = random.choice([8, 9, 10, 11])
            tu_ti_so = random.choice([mau_ti_so - 1, mau_ti_so + 1])
            
            # Chọn v1 sao cho v1 * tu / mau là số thập phân 1 chữ số hoặc nguyên
            k_v = Decimal(random.choice(['3.5', '4.5', '5.5']))
            v1 = k_v * Decimal(mau_ti_so)
            v2 = k_v * Decimal(tu_ti_so)
            v_tong = v1 + v2
            
            t_gap = Decimal(random.choice(['1.2', '1.5', '1.6', '1.8', '2.4', '2.5']))
            quang_duong = v_tong * t_gap
            
            if quang_duong * 100 == int(quang_duong * 100):
                kq_str = str(t_gap.normalize()).replace('.', ',')
                if len(kq_str) <= 4:
                    break
        
        s_ab = str(int(quang_duong)) if quang_duong == int(quang_duong) else str(quang_duong.normalize()).replace('.', ',')
        s_v1 = str(int(v1)) if v1 == int(v1) else str(v1.normalize()).replace('.', ',')
        s_v2 = str(int(v2)) if v2 == int(v2) else str(v2.normalize()).replace('.', ',')
        s_vtong = str(int(v_tong)) if v_tong == int(v_tong) else str(v_tong.normalize()).replace('.', ',')
        
        noidungcauhoi = (
            '''Hai xe máy cùng xuất phát một lúc từ hai địa điểm $A$ và $B$ cách nhau $%s\\text{ km}$ và đi ngược chiều nhau. Xe đi từ $A$ có vận tốc $%s\\text{ km/h}$, xe đi từ $B$ có vận tốc bằng $\\dfrac{%s}{%s}$ vận tốc xe đi từ $A$. Hỏi sau bao nhiêu giờ kể từ lúc xuất phát thì hai xe gặp nhau?'''
            % (s_ab, s_v1, tu_ti_so, mau_ti_so)
        )
        
        loigiai = (
            '''Vận tốc của xe máy đi từ $B$ là:\\\\
            $%s \\cdot \\dfrac{%s}{%s} = %s\\text{ (km/h)}$.\\\\
            Tổng vận tốc của hai xe máy là:\\\\
            $%s + %s = %s\\text{ (km/h)}$.\\\\
            Thời gian kể từ lúc xuất phát đến khi hai xe gặp nhau là:\\\\
            $%s : %s = %s$ (giờ).'''
            % (s_v1, tu_ti_so, mau_ti_so, s_v2,
               s_v1, s_v2, s_vtong,
               s_ab, s_vtong, kq_str)
        )
        
        dapan = '\\shortans[0]{$%s$}\n' % kq_str

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
