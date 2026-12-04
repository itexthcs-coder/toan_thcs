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


def bt_dang20_p3_b1_c1_ds7(self):
    # Khai báo biến
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        p1_frac, p2_tp, p2_frac = random.choice([
            (Rational(1, 3), 0.4, Rational(2, 5)),
            (Rational(1, 4), 0.4, Rational(2, 5)),
            (Rational(1, 5), 0.5, Rational(1, 2)),
            (Rational(1, 3), 0.25, Rational(1, 4))
        ])
        p3_frac = 1 - p1_frac - p2_frac
        
        mau_p3 = int(p3_frac.q)
        tong_von = mau_p3 * random.choice([60, 80, 100, 120])
        von_nguoi_3 = int(tong_von * p3_frac)
        
        kq_str = str(tong_von)
        p2_tp_str = str(p2_tp).replace('.', ',')
        
        # Câu hỏi
        noidungcauhoi = ('''Ba nhà đầu tư cùng góp vốn thành lập một công ty khởi nghiệp theo tỉ lệ được thống kê trong bảng sau:\\\\
\\begin{center}
\\begin{tabular}{|l|c|}
\\hline
\\textbf{Nhà đầu tư} & \\textbf{Mức đóng góp} \\\\
\\hline
Người thứ nhất & $%s$ tổng số vốn \\\\
\\hline
Người thứ hai & $%s$ tổng số vốn \\\\
\\hline
Người thứ ba & $%s$ triệu đồng (phần còn lại) \\\\
\\hline
\\end{tabular}
\\end{center}
Tổng số vốn của công ty là bao nhiêu triệu đồng?'''
                         % (latex(p1_frac), p2_tp_str, von_nguoi_3))
        
        # Đáp án
        dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))
        
        # Nội dung lời giải
        loigiai = ('''Đổi số thập phân $%s = %s$.\\\\
Phân số chỉ phần vốn đóng góp của người thứ ba so với tổng số vốn là:\\\\
$1 - %s - %s = %s$ (tổng số vốn).\\\\
Vì người thứ ba góp $%s$ triệu đồng ứng với $%s$ tổng số vốn nên tổng số vốn của công ty là:\\\\
$%s : %s = %s$ (triệu đồng).\\\\
Vậy tổng số vốn của công ty là $%s$ triệu đồng.'''
                   % (p2_tp_str, latex(p2_frac),
                      latex(p1_frac), latex(p2_frac), latex(p3_frac),
                      von_nguoi_3, latex(p3_frac),
                      von_nguoi_3, latex(p3_frac), kq_str, kq_str))
    
    # Xuất câu hỏi với đáp án
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
