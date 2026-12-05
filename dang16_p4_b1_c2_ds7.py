# -*- coding: utf-8 -*-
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
from sympy.abc import x, y, z, t
from math import degrees
import openpyxl
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font
from openpyxl.utils import get_column_letter
from sympy import simplify, collect
from itertools import combinations
import itertools
from PyQt5.QtCore import QSettings
import time
from functools import wraps
from nacl.signing import VerifyKey
from nacl.encoding import HexEncoder
from nacl.exceptions import BadSignatureError
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from mpl_toolkits.mplot3d import Axes3D

def fmt_vn(val):
    return str(val).replace('.', ',')

def fmt_int_vn(n):
    return f"{int(n):,}".replace(',', '.')

def bt_dang16_p4_b1_c2_ds7(self):
    # Dạng 16: Ứng dụng trong chia khối lượng hàng hóa / nông sản và đóng gói
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        so_bao = random.choice([9, 11])
        tong_kg = random.choice([i for i in range(210, 350) if i % so_bao != 0])
        
        nguyen = tong_kg // so_bao
        du = tong_kg % so_bao
        
        if so_bao == 9:
            ck = str(du)
        else:
            ck = '%02d' % (du * 9)
            
        so_tp_str = '%s,(%s)' % (nguyen, ck)
        val_dec = Decimal(tong_kg) / Decimal(so_bao)
        val_rt = val_dec.quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)
        tong_nhan = val_rt * so_bao
        chenh_lech = abs(Decimal(tong_kg) - tong_nhan)
        loai_chenh = 'ít hơn' if tong_nhan < tong_kg else 'nhiều hơn'
        
        noidungcauhoi = ("""Một hợp tác xã thu hoạch được $%s\\text{ kg}$ hạt điều và muốn chia đều vào $%s$ bao tải lớn để vận chuyển.\\\\*
\\begin{enumEX}[a)]{1}
\\item Viết khối lượng hạt điều trong mỗi bao dưới dạng số thập phân vô hạn tuần hoàn (đơn vị: $\\text{kg}$).
\\item Để in nhãn mác dán lên bao bì, người quản lí cần làm tròn khối lượng mỗi bao với độ chính xác $0,05\\text{ kg}$. Hỏi trên mỗi nhãn mác ghi khối lượng là bao nhiêu? Nếu cộng tổng khối lượng ghi trên nhãn của cả $%s$ bao thì chênh lệch bao nhiêu ki-lô-gam so với thực tế?
\\end{enumEX}""" % (tong_kg, so_bao, so_bao))
        
        loigiai = ("""\\begin{enumEX}[a)]{1}
\\item Khối lượng hạt điều thực tế trong mỗi bao là:
$$\\dfrac{%s}{%s} = %s\\text{ (kg)}$$
\\item Độ chính xác $0,05\\text{ kg}$ tương ứng với hàng làm tròn là hàng phần mười.\\\\*
Làm tròn số $%s$ đến hàng phần mười, ta được: $%s \\approx %s\\text{ (kg)}$.\\\\*
Vậy trên mỗi nhãn mác ghi khối lượng là $%s\\text{ kg}$.\\\\*
Tổng khối lượng ghi trên nhãn của cả $%s$ bao là:
$$%s \\cdot %s = %s\\text{ (kg)}$$
So với khối lượng thực tế ban đầu ($%s\\text{ kg}$), tổng khối lượng ghi trên nhãn %s thực tế là: $%s\\text{ kg}$.
\\end{enumEX}""" % (
            tong_kg, so_bao, so_tp_str,
            so_tp_str, so_tp_str, fmt_vn(val_rt),
            fmt_vn(val_rt), so_bao,
            fmt_vn(val_rt), so_bao, fmt_vn(tong_nhan),
            tong_kg, loai_chenh, fmt_vn(chenh_lech)
        ))
        
    content = ('\\begin{minipage}{\\textwidth}\n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '}\n' +
               '\\end{ex}\n\\end{minipage}\n\n')
    return content
