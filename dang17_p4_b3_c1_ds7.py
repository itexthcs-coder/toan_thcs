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


def bt_dang17_p4_b3_c1_ds7(self):
    # Dạng 17: Ứng dụng Tin học – Tính số tệp tin lưu trữ bằng chia hai lũy thừa cơ số 2
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        gb_exp = random.choice([4, 5, 6, 7])
        gb_val = 2 ** gb_exp
        kb_exp = random.choice([6, 7, 8, 9])
        kb_val = 2 ** kb_exp
        tong_kb_exp = gb_exp + 20
        kq_exp = tong_kb_exp - kb_exp
        
        noidungcauhoi = ("""Trong tin học, các đơn vị đo dung lượng bộ nhớ được quy đổi theo lũy thừa của $2$ như bảng dưới đây:\\\\
\\begin{center}
\\begin{tabular}{|c|c|c|}
\\hline
$1\\text{ KB} = 2^{10}\\text{ Byte}$ & $1\\text{ MB} = 2^{10}\\text{ KB}$ & $1\\text{ GB} = 2^{10}\\text{ MB}$ \\
\\hline
\\end{tabular}
\\end{center}
Một chiếc thẻ nhớ có dung lượng $%s\\text{ GB}$ có thể chứa được tối đa bao nhiêu tệp tin văn bản, biết mỗi tệp tin có dung lượng trung bình là $%s\\text{ KB}$? (Viết kết quả dưới dạng lũy thừa của $2$).""" % (
            gb_val, kb_val
        ))
        
        loigiai = ("""Ta quy đổi dung lượng của thẻ nhớ từ đơn vị $\\text{GB}$ sang đơn vị $\\text{KB}$:\\\\
$1\\text{ GB} = 2^{10}\\text{ MB} = 2^{10} \\cdot 2^{10}\\text{ KB} = 2^{20}\\text{ KB}$.\\\\
Vì $%s = 2^{%s}$ nên thẻ nhớ dung lượng $%s\\text{ GB}$ có tổng dung lượng là:\\\\
$2^{%s} \\cdot 2^{20} = 2^{%s + 20} = 2^{%s}\\text{ (KB)}$.\\\\
Dung lượng mỗi tệp tin là $%s\\text{ KB} = 2^{%s}\\text{ KB}$.\\\\
Số tệp tin văn bản tối đa mà thẻ nhớ có thể chứa được là:\\\\
$2^{%s} : 2^{%s} = 2^{%s - %s} = 2^{%s}$ (tệp tin).\\\\
Vậy thẻ nhớ có thể chứa tối đa $2^{%s}$ tệp tin văn bản.""" % (
            gb_val, gb_exp, gb_val,
            gb_exp, gb_exp, tong_kb_exp,
            kb_val, kb_exp,
            tong_kb_exp, kb_exp, tong_kb_exp, kb_exp, kq_exp,
            kq_exp
        ))
        
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '\n}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
