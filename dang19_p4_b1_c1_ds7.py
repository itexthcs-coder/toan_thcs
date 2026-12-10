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

def bt_dang19_p4_b1_c1_ds7(self):
    # Dạng 19: Ứng dụng thực tế - Sai số gia công cơ khí
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        dk_chuan = random.choice([12, 15, 18, 20])
        bo_sp = random.choice([
            [("Chiếc số 1", "+\\dfrac{1}{25}", "+0,04", True), ("Chiếc số 2", "-\\dfrac{3}{50}", "-0,06", False), ("Chiếc số 3", "-0,045", "-0,045", True), ("Chiếc số 4", "+\\dfrac{1}{16}", "+0,0625", False)],
            [("Chiếc số 1", "-\\dfrac{1}{25}", "-0,04", True), ("Chiếc số 2", "+\\dfrac{3}{50}", "+0,06", False), ("Chiếc số 3", "+0,048", "+0,048", True), ("Chiếc số 4", "-\\dfrac{1}{16}", "-0,0625", False)]
        ])
        dat_list = [x[0] for x in bo_sp if x[3]]
        loai_list = [x[0] for x in bo_sp if not x[3]]
        
        noidungcauhoi = ("""Một xưởng cơ khí sản xuất chốt kim loại có đường kính tiêu chuẩn thiết kế là $%s\\text{ mm}$. Theo quy định kiểm định chất lượng, sai số cho phép của đường kính thực tế so với tiêu chuẩn nằm trong khoảng từ $-0,05\\text{ mm}$ đến $+0,05\\text{ mm}$ (tức là $-0,05 \\le x \\le +0,05$). Nhân viên KCS kiểm tra ngẫu nhiên bốn sản phẩm và ghi lại sai số đường kính như sau:\\\\
\\begin{center}
\\begin{tabular}{|l|c|c|c|c|}
\\hline
\\textbf{Sản phẩm} & %s & %s & %s & %s \\\\
\\hline
\\textbf{Sai số ($\\text{mm}$)} & $%s$ & $%s$ & $%s$ & $%s$ \\\\
\\hline
\\end{tabular}
\\end{center}
Hãy biểu diễn các sai số trên dưới dạng số thập phân để xác định những chiếc chốt kim loại nào đạt tiêu chuẩn xuất xưởng và những chiếc nào bị loại."""
                         % (dk_chuan,
                            bo_sp[0][0], bo_sp[1][0], bo_sp[2][0], bo_sp[3][0],
                            bo_sp[0][1], bo_sp[1][1], bo_sp[2][1], bo_sp[3][1]))
        
        loigiai = ("""Ta đổi các sai số dưới dạng phân số sang số thập phân:\\\\
- %s: $%s = %s\\text{ mm}$. Vì $-0,05 < %s < +0,05$ nên sản phẩm này \\textbf{đạt tiêu chuẩn}.\\\\
- %s: $%s = %s\\text{ mm}$. Vì sai số vượt ra ngoài khoảng $[-0,05; +0,05]$ nên sản phẩm này \\textbf{bị loại}.\\\\
- %s: $%s\\text{ mm}$. Vì $-0,05 < %s < +0,05$ nên sản phẩm này \\textbf{đạt tiêu chuẩn}.\\\\
- %s: $%s = %s\\text{ mm}$. Vì sai số vượt ra ngoài khoảng $[-0,05; +0,05]$ nên sản phẩm này \\textbf{bị loại}.\\\\
Vậy các sản phẩm đạt tiêu chuẩn xuất xưởng là: %s; các sản phẩm bị loại là: %s."""
                   % (bo_sp[0][0], bo_sp[0][1], bo_sp[0][2], bo_sp[0][2],
                      bo_sp[1][0], bo_sp[1][1], bo_sp[1][2],
                      bo_sp[2][0], bo_sp[2][1], bo_sp[2][1],
                      bo_sp[3][0], bo_sp[3][1], bo_sp[3][2],
                      " và ".join(dat_list), " và ".join(loai_list)))
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '\n}\n' +
               '\\end{ex}\n\\end{minipage}\n\n')
    return content
