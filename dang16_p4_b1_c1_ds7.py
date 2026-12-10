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

def bt_dang16_p4_b1_c1_ds7(self):
    # Dạng 16: Ứng dụng thực tế - Thành tích chạy cự li ngắn 100m
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        bo_tt = random.choice([
            [("An", "11,45", 11.45), ("Bình", "11\\dfrac{2}{5}", 11.4), ("Cường", "\\dfrac{23}{2}", 11.5), ("Dũng", "11,38", 11.38)],
            [("An", "12,15", 12.15), ("Bình", "12\\dfrac{1}{4}", 12.25), ("Cường", "\\dfrac{61}{5}", 12.2), ("Dũng", "12,08", 12.08)],
            [("An", "11,65", 11.65), ("Bình", "11\\dfrac{3}{5}", 11.6), ("Cường", "\\dfrac{47}{4}", 11.75), ("Dũng", "11,72", 11.72)]
        ])
        sx = sorted(bo_tt, key=lambda item: item[2])
        
        noidungcauhoi = ("""Trong vòng loại môn chạy cự li ngắn $100\\text{ m}$ nam chuẩn bị cho Hội khỏe Phù Đổng, thành tích của bốn vận động viên được ghi lại trong bảng sau:\\\\
\\begin{center}
\\begin{tabular}{|l|c|c|c|c|}
\\hline
\\textbf{Vận động viên} & %s & %s & %s & %s \\\\
\\hline
\\textbf{Thời gian (giây)} & $%s$ & $%s$ & $%s$ & $%s$ \\\\
\\hline
\\end{tabular}
\\end{center}
Biết rằng vận động viên nào có thời gian chạy ít hơn thì xếp hạng cao hơn. Hãy sắp xếp thứ tự xếp hạng từ giải Nhất đến giải Tư cho bốn vận động viên trên."""
                         % (bo_tt[0][0], bo_tt[1][0], bo_tt[2][0], bo_tt[3][0],
                            bo_tt[0][1], bo_tt[1][1], bo_tt[2][1], bo_tt[3][1]))
        
        binh_tp = str(bo_tt[1][2]).replace('.', ',')
        cuong_tp = str(bo_tt[2][2]).replace('.', ',')
        sx_tp = " < ".join([str(item[2]).replace('.', ',') for item in sx])
        
        loigiai = ("""Ta đổi các số hữu tỉ biểu thị thời gian chạy về dạng số thập phân:\\\\
- Vận động viên %s: $%s\\text{ giây}$;\\\\
- Vận động viên %s: $%s = %s\\text{ giây}$;\\\\
- Vận động viên %s: $%s = %s\\text{ giây}$;\\\\
- Vận động viên %s: $%s\\text{ giây}$.\\\\
So sánh các số thập phân theo thứ tự tăng dần (thời gian chạy từ ít nhất đến nhiều nhất), ta có:\\\\
$%s$.\\\\
Vậy thứ tự xếp hạng của các vận động viên như sau:\\\\
- Giải Nhất: %s ($%s\\text{ giây}$);\\\\
- Giải Nhì: %s ($%s\\text{ giây}$);\\\\
- Giải Ba: %s ($%s\\text{ giây}$);\\\\
- Giải Tư: %s ($%s\\text{ giây}$)."""
                   % (bo_tt[0][0], bo_tt[0][1],
                      bo_tt[1][0], bo_tt[1][1], binh_tp,
                      bo_tt[2][0], bo_tt[2][1], cuong_tp,
                      bo_tt[3][0], bo_tt[3][1],
                      sx_tp,
                      sx[0][0], sx[0][1],
                      sx[1][0], sx[1][1],
                      sx[2][0], sx[2][1],
                      sx[3][0], sx[3][1]))
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '\n}\n' +
               '\\end{ex}\n\\end{minipage}\n\n')
    return content
