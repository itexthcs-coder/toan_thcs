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


def bt_dang6_p3_b1_c1_ds7(self):
    # Khai báo biến
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        ns_hung = random.choice([5, 6, 7, 8, 9])
        gio_hung_nguyen = random.choice([2, 3])
        sp_hung = int(ns_hung * (gio_hung_nguyen + 0.5))
        
        gio_dung = random.choice([3.5, 4.5])
        sp_dung = math.ceil((ns_hung + 0.2) * gio_dung)
        ns_dung_val = sp_dung / gio_dung
        ns_dung_dec = Decimal(str(ns_dung_val)).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
        
        gio_hung_tp_str = str(gio_hung_nguyen + 0.5).replace('.', ',')
        gio_dung_str = str(gio_dung).replace('.', ',')
        ns_dung_str = str(ns_dung_dec).replace('.', ',')
        kq_str = str(ns_hung)
        
        # Câu hỏi
        noidungcauhoi = ('''Năng suất lao động được tính bằng tỉ số giữa số sản phẩm làm được và thời gian hoàn thành (tính theo giờ). Kết quả làm việc của hai công nhân được ghi lại trong bảng sau:\\\\
\\begin{center}
\\begin{tabular}{|l|c|c|}
\\hline
\\textbf{Công nhân} & \\textbf{Số sản phẩm} & \\textbf{Thời gian (giờ)} \\\\
\\hline
Bác Hùng & $%s$ & $%s\\dfrac{1}{2}$ \\\\
\\hline
Bác Dũng & $%s$ & $%s$ \\\\
\\hline
\\end{tabular}
\\end{center}
Năng suất làm việc (số sản phẩm/giờ) của người làm chậm hơn là bao nhiêu?'''
                         % (sp_hung, gio_hung_nguyen, sp_dung, gio_dung_str))
        
        # Đáp án
        dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))
        
        # Nội dung lời giải
        loigiai = ('''Đổi $%s\\dfrac{1}{2} = %s$.\\\\
Năng suất làm việc của bác Hùng là:\\\\
$\\dfrac{%s}{%s} = %s$ (sản phẩm/giờ).\\\\
Năng suất làm việc của bác Dũng là:\\\\
$\\dfrac{%s}{%s} \\approx %s$ (sản phẩm/giờ).\\\\
Vì $%s < %s$ nên bác Hùng làm chậm hơn bác Dũng.\\\\
Vậy năng suất làm việc của người làm chậm hơn là $%s$ sản phẩm/giờ.'''
                   % (gio_hung_nguyen, gio_hung_tp_str,
                      sp_hung, gio_hung_tp_str, kq_str,
                      sp_dung, gio_dung_str, ns_dung_str,
                      kq_str, ns_dung_str, kq_str))
    
    # Xuất câu hỏi với đáp án
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
