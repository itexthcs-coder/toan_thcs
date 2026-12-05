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

def bt_dang20_p3_b4_c1_ds7(self):
    # Dạng 20: Bài toán thực tế tính điểm thi bắn cung kèm bảng biểu
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        while True:
            tong_mui = 20
            d_hong_dec = random.choice([95, 100, 105])
            d_ngoai_dec = random.choice([45, 50, 55])
            d_truot_dec = random.choice([15, 20, 25])
            
            m_hong = random.randint(10, 14)
            m_ngoai = random.randint(3, 5)
            m_truot = tong_mui - m_hong - m_ngoai
            
            tong_diem = (m_hong * Rational(d_hong_dec, 10) +
                         m_ngoai * Rational(d_ngoai_dec, 10) -
                         m_truot * Rational(d_truot_dec, 10))
            dec_kq = Decimal(tong_diem.p) / Decimal(tong_diem.q)
            if len(str(dec_kq).replace('.', ',')) <= 4 and 0 < float(tong_diem) < 9999:
                break
        
        dh_str = str(Decimal(d_hong_dec)/Decimal(10)).replace('.', ',')
        dn_str = str(Decimal(d_ngoai_dec)/Decimal(10)).replace('.', ',')
        dt_str = str(Decimal(d_truot_dec)/Decimal(10)).replace('.', ',')
        
        diem_hong = str(Decimal((m_hong * Rational(d_hong_dec, 10)).p)/Decimal((m_hong * Rational(d_hong_dec, 10)).q)).replace('.', ',')
        diem_ngoai = str(Decimal((m_ngoai * Rational(d_ngoai_dec, 10)).p)/Decimal((m_ngoai * Rational(d_ngoai_dec, 10)).q)).replace('.', ',')
        diem_truot = str(Decimal((m_truot * Rational(d_truot_dec, 10)).p)/Decimal((m_truot * Rational(d_truot_dec, 10)).q)).replace('.', ',')
        kq_str = str(dec_kq).replace('.', ',')
        
        noidungcauhoi = ('''Trong một cuộc thi bắn cung, mỗi vận động viên bắn $%s$ mũi tên. Quy định tính điểm cho mỗi mũi tên được cho trong bảng sau:\\\\
\\begin{center}
\\begin{tabular}{|l|c|}
\\hline
\\textbf{Kết quả bắn} & \\textbf{Điểm số} \\\\
\\hline
Trúng hồng tâm & $+%s$ điểm \\\\
\\hline
Trúng vòng ngoài & $+%s$ điểm \\\\
\\hline
Bắn trượt & $-%s$ điểm \\\\
\\hline
\\end{tabular}
\\end{center}
Vận động viên Lan bắn được $%s$ mũi trúng hồng tâm, $%s$ mũi trúng vòng ngoài và các mũi còn lại bị trượt. Tổng số điểm của Lan đạt được là bao nhiêu?'''
                         % (tong_mui, dh_str, dn_str, dt_str, m_hong, m_ngoai))
        
        loigiai = ('''Số mũi tên vận động viên Lan bắn trượt là:\\\\
$%s - %s - %s = %s$ (mũi tên).\\\\
Tổng số điểm của vận động viên Lan đạt được là:\\\\
$%s \\cdot %s + %s \\cdot %s - %s \\cdot %s = %s + %s - %s = %s$ (điểm).'''
                   % (tong_mui, m_hong, m_ngoai, m_truot,
                      m_hong, dh_str, m_ngoai, dn_str, m_truot, dt_str,
                      diem_hong, diem_ngoai, diem_truot, kq_str))
        
        dapan = '\\shortans[0]{$%s$}\n' % kq_str

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' + str(dapan) +
               '\\loigiai{\n' + str(loigiai) + '\n}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
