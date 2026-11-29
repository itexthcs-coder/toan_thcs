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

def bt_dang20_p3_b3_c9_hh8(self):
    # Dạng 20: Bài toán thực tế - Tính diện tích tôn lợp mái nhà hình chữ A
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        bo_ba = [(4, 3, 5), (12, 5, 13), (8, 6, 10), (15, 8, 17)]
        nua_day0, cao0, doc0 = random.choice(bo_ba)
        k = randint(1, 2)
        nua_day = k * nua_day0
        day = 2 * nua_day
        cao = k * cao0
        doc = k * doc0
        dai_nha = randint(10, 20)
        dien_tich_1_mai = doc * dai_nha
        tong_dien_tich = 2 * dien_tich_1_mai
        cao_sq = cao ** 2
        nua_day_sq = nua_day ** 2
        doc_sq = doc ** 2
        kq_str = str(tong_dien_tich)

        noidungcauhoi = ('''Một mái nhà hình chữ A có mặt cắt ngang là một tam giác cân $ABC$ ($AB = AC$) với chiều rộng phần trần ngang $BC = %s~\\text{m}$ và chiều cao từ trần lên đến đỉnh nóc mái $AH = %s~\\text{m}$. Người ta cần lợp tôn cho cả hai bên mái dọc theo chiều dài ngôi nhà là $%s~\\text{m}$. Tính tổng diện tích tôn cần dùng để lợp kín hai bên mái nhà đó (bỏ qua phần mép nối, đơn vị: $\\text{m}^2$).\\
        \\begin{center}
        \\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
        \\coordinate (B) at (0,0);
        \\coordinate (C) at (4,0);
        \\coordinate (H) at (2,0);
        \\coordinate (A) at (2,2.0);
        \\draw[line width=1pt] (A)--(B)--(C)--cycle (A)--(H);
        \\draw[line width=1pt] (2,0.22)--(2.22,0.22)--(2.22,0);
        \\fill (A) circle (1pt) node[above] {$A$};
        \\fill (B) circle (1pt) node[below left] {$B$};
        \\fill (C) circle (1pt) node[below right] {$C$};
        \\fill (H) circle (1pt) node[below] {$H$};
        \\end{tikzpicture}
        \\end{center}''' % (day, cao, dai_nha))

        dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))

        loigiai = ('''Mặt cắt ngang của mái nhà là tam giác $ABC$ cân tại $A$ có đường cao $AH = %s~(\\text{m})$ nên $AH$ đồng thời là đường trung tuyến ứng với cạnh đáy $BC$.\\
        Suy ra $BH = HC = \\dfrac{BC}{2} = \\dfrac{%s}{2} = %s~(\\text{m})$.\\
        Áp dụng định lí Pythagore cho tam giác $ABH$ vuông tại $H$, chiều dài sườn dốc mái nhà $AB$ là:\\
        $AB^2 = AH^2 + BH^2 = %s^2 + %s^2 = %s + %s = %s \\Rightarrow AB = \\sqrt{%s} = %s~(\\text{m})$.\\
        Mỗi bên mái nhà là một hình chữ nhật có chiều rộng bằng chiều dài sườn dốc $%s~(\\text{m})$ và chiều dài bằng chiều dài ngôi nhà $%s~(\\text{m})$.\\
        Diện tích một bên mái nhà là: $%s \\cdot %s = %s~(\\text{m}^2)$.\\
        Tổng diện tích tôn cần dùng để lợp kín cả hai bên mái nhà là: $2 \\cdot %s = %s~(\\text{m}^2)$.'''
                   % (cao,
                      day, nua_day,
                      cao, nua_day, cao_sq, nua_day_sq, doc_sq, doc_sq, doc,
                      doc, dai_nha,
                      doc, dai_nha, dien_tich_1_mai,
                      dien_tich_1_mai, tong_dien_tich))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{\n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
