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

def bt_dang18_p4_b1_c1_ds7(self):
    # Dạng 18: Ứng dụng thực tế - Quản lý chi tiêu cá nhân
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        bo_tc = random.choice([
            [("Mai", "+\\dfrac{3}{4}", 0.75, "\\dfrac{3}{4}"), ("Nam", "-0,65", -0.65, "-\\dfrac{13}{20}"), ("Lan", "-\\dfrac{7}{10}", -0.7, "-\\dfrac{7}{10}"), ("Hùng", "+0,8", 0.8, "\\dfrac{4}{5}")],
            [("Mai", "+\\dfrac{4}{5}", 0.8, "\\dfrac{4}{5}"), ("Nam", "-0,75", -0.75, "-\\dfrac{3}{4}"), ("Lan", "-\\dfrac{17}{20}", -0.85, "-\\dfrac{17}{20}"), ("Hùng", "+0,72", 0.72, "\\dfrac{18}{25}")]
        ])
        tot_nhat = max(bo_tc, key=lambda x: x[2])
        tham_hut_nhat = min(bo_tc, key=lambda x: x[2])
        
        noidungcauhoi = ("""Cuối tháng, bốn bạn học sinh lớp 7 tổng kết số dư trong quỹ tiết kiệm cá nhân so với mức chi tiêu dự kiến ban đầu (số dương biểu thị số tiền tiết kiệm dư ra, số âm biểu thị số tiền thâm hụt phải vay thêm từ bố mẹ) như bảng sau:\\\\
\\begin{center}
\\begin{tabular}{|l|c|c|c|c|}
\\hline
\\textbf{Học sinh} & %s & %s & %s & %s \\\\
\\hline
\\textbf{Chênh lệch (triệu đồng)} & $%s$ & $%s$ & $%s$ & $%s$ \\\\
\\hline
\\end{tabular}
\\end{center}
Hỏi bạn nào quản lý tài chính tốt nhất (dư nhiều nhất) và bạn nào bị thâm hụt nhiều nhất? Viết các mức chênh lệch đó dưới dạng phân số tối giản."""
                         % (bo_tc[0][0], bo_tc[1][0], bo_tc[2][0], bo_tc[3][0],
                            bo_tc[0][1], bo_tc[1][1], bo_tc[2][1], bo_tc[3][1]))
        
        loigiai = ("""Ta đổi tất cả các mức chênh lệch sang số thập phân để so sánh:\\\\
- Bạn %s: $%s = +%s$ (triệu đồng);\\\\
- Bạn %s: $%s$ (triệu đồng);\\\\
- Bạn %s: $%s = %s$ (triệu đồng);\\\\
- Bạn %s: $%s$ (triệu đồng).\\\\
So sánh các số hữu tỉ trên: $%s < %s < +%s < +%s$.\\\\
- Số hữu tỉ lớn nhất là $+%s$ (triệu đồng), ứng với bạn \\textbf{%s}. Viết dưới dạng phân số tối giản là $%s$ (triệu đồng).\\\\
- Số hữu tỉ nhỏ nhất là $%s$ (triệu đồng), ứng với bạn \\textbf{%s}. Viết dưới dạng phân số tối giản là $%s$ (triệu đồng)."""
                   % (bo_tc[0][0], bo_tc[0][1], str(bo_tc[0][2]).replace('.', ','),
                      bo_tc[1][0], bo_tc[1][1],
                      bo_tc[2][0], bo_tc[2][1], str(bo_tc[2][2]).replace('.', ','),
                      bo_tc[3][0], bo_tc[3][1],
                      str(tham_hut_nhat[2]).replace('.', ','),
                      str([x[2] for x in bo_tc if x[2] < 0 and x != tham_hut_nhat][0]).replace('.', ','),
                      str([x[2] for x in bo_tc if x[2] > 0 and x != tot_nhat][0]).replace('.', ','),
                      str(tot_nhat[2]).replace('.', ','),
                      str(tot_nhat[2]).replace('.', ','), tot_nhat[0], tot_nhat[3],
                      str(tham_hut_nhat[2]).replace('.', ','), tham_hut_nhat[0], tham_hut_nhat[3]))
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '\n}\n' +
               '\\end{ex}\n\\end{minipage}\n\n')
    return content
