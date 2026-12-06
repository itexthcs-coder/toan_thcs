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



def bt_dang17_p3_b2_c1_ds7(self):
    # Dạng 17: Bài toán thực tế - Độ cao của tàu ngầm so với mực nước biển
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        while True:
            h0 = Decimal(random.choice(['-185.5', '-164.5', '-210.5', '-142.5', '-195.5']))
            v_noi = Decimal(random.choice(['2.4', '2.6', '3.2', '3.5', '1.8']))
            t_noi = random.choice([10, 15, 20, 25])
            
            tu_lan = random.choice([35, 45, 55, 65, 75])
            h_lan_dec = Decimal(tu_lan) / Decimal(2)
            
            h_cuoi = h0 + v_noi * Decimal(t_noi) - h_lan_dec
            kq_str = str(int(h_cuoi)) if h_cuoi == int(h_cuoi) else str(h_cuoi.normalize()).replace('.', ',')
            if len(kq_str) <= 4 and -999 < float(h_cuoi) < 0:
                break
        
        s_h0 = str(h0).replace('.', ',')
        s_v = str(v_noi).replace('.', ',')
        s_noi_total = str(int(v_noi * t_noi)) if (v_noi * t_noi) == int(v_noi * t_noi) else str((v_noi * t_noi).normalize()).replace('.', ',')
        s_lan_frac = "\\dfrac{%s}{2}" % tu_lan
        s_lan_dec = str(h_lan_dec.normalize()).replace('.', ',')
        
        noidungcauhoi = (
            '''Một tàu ngầm khảo sát đại dương đang ở độ cao $%s\\text{ m}$ so với mực nước biển. Để tránh dòng hải lưu mạnh, tàu nổi lên trên với vận tốc $%s\\text{ m/phút}$ trong $%s$ phút, sau đó lại lặn sâu thêm $%s\\text{ m}$. Hỏi sau hai giai đoạn trên, tàu ngầm ở độ cao bao nhiêu mét so với mực nước biển?'''
            % (s_h0, s_v, t_noi, s_lan_frac)
        )
        
        loigiai = (
            '''Quãng đường tàu ngầm nổi lên trong $%s$ phút đầu là:\\\\
            $%s \\cdot %s = %s\\text{ (m)}$.\\\\
            Đổi độ sâu tàu lặn thêm ở giai đoạn hai: $%s = %s\\text{ (m)}$.\\\\
            Độ cao mới của tàu ngầm so với mực nước biển là:\\\\
            $%s + %s - %s = %s\\text{ (m)}$.'''
            % (t_noi, s_v, t_noi, s_noi_total,
               s_lan_frac, s_lan_dec,
               s_h0, s_noi_total, s_lan_dec, kq_str)
        )
        
        dapan = '\\shortans[0]{$%s$}\n' % kq_str

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
