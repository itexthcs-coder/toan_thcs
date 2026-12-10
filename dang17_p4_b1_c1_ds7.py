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

def bt_dang17_p4_b1_c1_ds7(self):
    # Dạng 17: Ứng dụng thực tế - Độ cao địa hình và độ sâu đáy biển
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        bo_dd = random.choice([
            [("Đỉnh Fansipan", "+3,143", 3.143), ("Rãnh Mariana", "-10\\dfrac{9}{10}", -10.9), ("Biển Chết", "-0,43", -0.43), ("Cao nguyên Lâm Viên", "+\\dfrac{3}{2}", 1.5)],
            [("Đỉnh Ngọc Linh", "+2,598", 2.598), ("Vực thẳm Puerto Rico", "-8\\dfrac{3}{5}", -8.6), ("Thung lũng Chết", "-0,086", -0.086), ("Đỉnh Mẫu Sơn", "+\\dfrac{7}{5}", 1.4)]
        ])
        sx_tang = sorted(bo_dd, key=lambda x: x[2])
        gan_nhat = min(bo_dd, key=lambda x: abs(x[2]))
        
        noidungcauhoi = ("""Mực nước biển trung bình được quy ước là mốc $0\\text{ km}$. Các vị trí cao hơn mực nước biển được biểu diễn bằng số hữu tỉ dương, các vị trí thấp hơn mực nước biển được biểu diễn bằng số hữu tỉ âm. Cho bảng thông số độ cao/độ sâu của bốn địa điểm sau:\\\\
\\begin{center}
\\begin{tabular}{|l|c|}
\\hline
\\textbf{Địa điểm} & \\textbf{Độ cao so với mực nước biển ($\\text{km}$)} \\\\
\\hline
%s & $%s$ \\\\
\\hline
%s & $%s$ \\\\
\\hline
%s & $%s$ \\\\
\\hline
%s & $%s$ \\\\
\\hline
\\end{tabular}
\\end{center}
a) Hãy sắp xếp độ cao của bốn địa điểm trên theo thứ tự tăng dần.\\\\
b) Trên trục số thẳng đứng (chiều dương hướng lên trên, gốc $O$ là mực nước biển), địa điểm nào nằm gần gốc $O$ nhất? Giải thích."""
                         % (bo_dd[0][0], bo_dd[0][1],
                            bo_dd[1][0], bo_dd[1][1],
                            bo_dd[2][0], bo_dd[2][1],
                            bo_dd[3][0], bo_dd[3][1]))
        
        d2_tp = str(bo_dd[1][2]).replace('.', ',')
        d4_tp = str(bo_dd[3][2]).replace('.', ',')
        sx_tp_str = " < ".join([str(x[2]).replace('.', ',') for x in sx_tang])
        sx_ten_str = ", ".join(["%s ($%s\\text{ km}$)" % (x[0], x[1]) for x in sx_tang])
        
        loigiai = ("""\\begin{enumEX}[a)]{1}
\\item Đổi các hỗn số và phân số về dạng số thập phân:\\\\
- %s: $%s = %s\\text{ km}$;\\\\
- %s: $%s = +%s\\text{ km}$.\\\\
Sắp xếp các số hữu tỉ theo thứ tự tăng dần: $%s$.\\\\
Vậy thứ tự các địa điểm có độ cao tăng dần là: %s.
\\item Khoảng cách từ điểm biểu diễn mỗi địa điểm đến gốc $O$ trên trục số lần lượt là: $%s\\text{ km}$; $%s\\text{ km}$; $%s\\text{ km}$; $%s\\text{ km}$.\\\\
Vì $%s$ là giá trị nhỏ nhất trong bốn khoảng cách trên nên địa điểm nằm gần gốc $O$ (gần mực nước biển) nhất là \\textbf{%s}.
\\end{enumEX}"""
                   % (bo_dd[1][0], bo_dd[1][1], d2_tp,
                      bo_dd[3][0], bo_dd[3][1], d4_tp,
                      sx_tp_str, sx_ten_str,
                      str(abs(bo_dd[0][2])).replace('.', ','),
                      str(abs(bo_dd[1][2])).replace('.', ','),
                      str(abs(bo_dd[2][2])).replace('.', ','),
                      str(abs(bo_dd[3][2])).replace('.', ','),
                      str(abs(gan_nhat[2])).replace('.', ','),
                      gan_nhat[0]))
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '\n}\n' +
               '\\end{ex}\n\\end{minipage}\n\n')
    return content
