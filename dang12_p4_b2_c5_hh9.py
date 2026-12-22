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

def bt_dang12_p4_b2_c5_hh9(self):
    def fmt_dec(d):
        s = format(d.normalize(), 'f')
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')

    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        bo_ham = [
            (Decimal('3.9'), Decimal('1.5'), Decimal('3.6')),
            (Decimal('4.25'), Decimal('2'), Decimal('3.75')),
            (Decimal('5'), Decimal('1.4'), Decimal('4.8')),
            (Decimal('5'), Decimal('3'), Decimal('4')),
            (Decimal('5.2'), Decimal('2'), Decimal('4.8')),
            (Decimal('6.25'), Decimal('1.75'), Decimal('6')),
            (Decimal('6.5'), Decimal('2.5'), Decimal('6'))
        ]
        R_dec, OH_dec, AH_dec = random.choice(bo_ham)
        AB_dec = 2 * AH_dec
        R_str = fmt_dec(R_dec)
        OH_str = fmt_dec(OH_dec)
        AH_str = fmt_dec(AH_dec)
        AB_str = fmt_dec(AB_dec)
        R_sq_str = fmt_dec(R_dec**2)
        OH_sq_str = fmt_dec(OH_dec**2)
        AH_sq_str = fmt_dec(AH_dec**2)

        nua_xe_list = [x for x in [Decimal('1.4'), Decimal('1.6'), Decimal('1.8'), Decimal('2.0'), Decimal('2.2')] if x < AH_dec - Decimal('0.5')]
        nua_xe_dec = random.choice(nua_xe_list)
        rong_xe_dec = 2 * nua_xe_dec
        rong_xe_str = fmt_dec(rong_xe_dec)
        nua_xe_str = fmt_dec(nua_xe_dec)

        mk_sq_dec = R_dec**2 - nua_xe_dec**2
        mk_sq_str = fmt_dec(mk_sq_dec)
        mk_dec = Decimal(str(math.sqrt(float(mk_sq_dec)))).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
        mk_str = fmt_dec(mk_dec)
        h_tt_dec = OH_dec + mk_dec
        h_tt_str = fmt_dec(h_tt_dec)

        qua_duoc = random.choice([True, False]) if h_tt_dec <= Decimal('7.0') else True
        if qua_duoc:
            cao_xe_dec = (h_tt_dec - random.choice([Decimal('0.8'), Decimal('1.2'), Decimal('1.5')])).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)
            if cao_xe_dec > Decimal('6.2'):
                cao_xe_dec = random.choice([Decimal('4.8'), Decimal('5.2'), Decimal('5.6'), Decimal('5.8')])
            if cao_xe_dec < Decimal('3.2'):
                cao_xe_dec = (h_tt_dec - Decimal('0.5')).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)
            so_sanh = '>'
            ket_luan = 'Vậy xe tải đi qua đường hầm hoàn toàn an toàn.'
        else:
            cao_xe_dec = (h_tt_dec + random.choice([Decimal('0.4'), Decimal('0.6'), Decimal('0.8')])).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)
            so_sanh = '<'
            ket_luan = 'Vậy xe tải không thể đi qua đường hầm an toàn vì sẽ chạm vào vòm hầm.'
        cao_xe_str = fmt_dec(cao_xe_dec)

        noidungcauhoi = ('''Một đường hầm giao thông có mặt cắt ngang là một phần hình tròn tâm $O$, bán kính $R = %s\\text{ m}$ với mặt đường nằm ngang là dây cung $AB$ (như hình vẽ). Biết tâm $O$ nằm cao hơn mặt đường $AB$ một khoảng $OH = %s\\text{ m}$.\\\\
                         a) Tính chiều rộng $AB$ của mặt đường bên trong đường hầm.\\\\
                         b) Một xe tải chuyên dụng có chiều rộng $%s\\text{ m}$ và chiều cao $%s\\text{ m}$ chạy chính giữa đường hầm. Hỏi xe tải có đi qua hầm an toàn mà không chạm vào vòm hầm hay không? Vì sao?
                         \\begin{center}
                         \\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
                         \\coordinate (O) at (0,0);
                         \\coordinate (A) at (-1.66,-0.7);
                         \\coordinate (B) at (1.66,-0.7);
                         \\coordinate (H) at (0,-0.7);
                         \\draw[line width=1pt] (B) arc (-23:203:1.8);
                         \\draw[line width=1pt] (A)--(B);
                         \\draw[line width=1pt, dashed] (O)--(A) (O)--(B) (O)--(H);
                         \\fill (O) circle (1pt) node[above] {$O$};
                         \\fill (A) circle (1pt) node[left] {$A$};
                         \\fill (B) circle (1pt) node[right] {$B$};
                         \\fill (H) circle (1pt) node[below] {$H$};
                         \\end{tikzpicture}
                         \\end{center}'''
                         % (R_str, OH_str, rong_xe_str, cao_xe_str))

        loigiai = ('''\\begin{enumEX}[a)]{1}
                        \\item Vì tam giác $OAB$ cân tại $O$ có đường cao $OH$ nên $H$ là trung điểm của $AB$.\\\\
                        Áp dụng định lí Pythagore trong tam giác $OHA$ vuông tại $H$, ta có:\\\\
                        $AH = \\sqrt{OA^2 - OH^2} = \\sqrt{%s^2 - %s^2} = \\sqrt{%s - %s} = \\sqrt{%s} = %s\\text{ m}$.\\\\
                        Vậy chiều rộng của mặt đường bên trong đường hầm là $AB = 2AH = 2 \\cdot %s = %s\\text{ m}$.
                        \\item Khi xe chạy chính giữa hầm, khoảng cách từ tim đường $H$ đến mép ngoài của xe là $\\dfrac{%s}{2} = %s\\text{ m}$.\\\\
                        Gọi $M$ là điểm trên vòm hầm thẳng đứng phía trên mép ngoài của xe và $K$ là hình chiếu của $M$ trên đường thẳng qua $O$ song song với $AB$, ta có $OK = %s\\text{ m}$.\\\\
                        Áp dụng định lí Pythagore trong tam giác $OKM$ vuông tại $K$, ta có:\\\\
                        $MK = \\sqrt{OM^2 - OK^2} = \\sqrt{%s^2 - %s^2} = \\sqrt{%s} \\approx %s\\text{ m}$.\\\\
                        Chiều cao thông thủy của hầm tại vị trí mép ngoài của xe là $OH + MK \\approx %s + %s = %s\\text{ m} %s %s\\text{ m}$.\\\\
                        %s
                        \\end{enumEX}'''
                   % (R_str, OH_str, R_sq_str, OH_sq_str, AH_sq_str, AH_str, AH_str, AB_str,
                      rong_xe_str, nua_xe_str, nua_xe_str,
                      R_str, nua_xe_str, mk_sq_str, mk_str,
                      OH_str, mk_str, h_tt_str, so_sanh, cao_xe_str, ket_luan))

    # Xuất câu hỏi tự luận
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) +
               '\\loigiai{ \n' +
               str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
