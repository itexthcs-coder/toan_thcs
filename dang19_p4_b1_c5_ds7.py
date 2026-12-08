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

def bt_dang19_p4_b1_c5_ds7(self):
    # Dạng 19 (Ứng dụng thực tế): Đánh giá chất lượng môi trường nước khu dân cư
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        chieu_dai = random.choice([12, 15, 18])

        noidungcauhoi = (
            '''Để đánh giá mức độ sạch của nguồn nước trên một dòng sông dài $%s\\text{ km}$ chảy qua địa bàn huyện (lần lượt đi qua vùng thượng nguồn rừng đầu nguồn, khu công nghiệp, khu dân cư đông đúc và khu công viên sinh thái ở cuối huyện), một nhóm tình nguyện viên chỉ lấy $3$ mẫu nước tại đoạn sông chảy qua khu công viên sinh thái để xét nghiệm. Sau khi thấy kết quả đạt chuẩn, nhóm kết luận: \\textit{``Nguồn nước toàn bộ con sông trên địa bàn huyện hoàn toàn không bị ô nhiễm''}.\\\\
a) Xác định loại dữ liệu thu được nếu xét nghiệm chỉ số độ đục của nước (đơn vị: NTU) và mức đánh giá chất lượng nước (Rất sạch, Sạch, Ô nhiễm nhẹ, Ô nhiễm nặng).\\\\
b) Chỉ ra sai lầm trong phương pháp thu thập dữ liệu của nhóm tình nguyện viên và đề xuất cách lấy mẫu hợp lí hơn.'''
            % (chieu_dai)
        )

        loigiai = (
            '''\\begin{enumEX}[a)]{1}
\\item Phân loại dữ liệu:\\\\
- Chỉ số độ đục của nước (đơn vị: NTU) là \\textbf{dữ liệu là số} (số liệu).\\\\
- Mức đánh giá chất lượng nước (Rất sạch, Sạch, Ô nhiễm nhẹ, Ô nhiễm nặng) là \\textbf{dữ liệu không là số có thể sắp xếp thứ tự}.
\\item Sai lầm và đề xuất:\\\\
- \\textit{Sai lầm:} Nhóm tình nguyện viên chỉ lấy mẫu nước ở duy nhất khu công viên sinh thái — nơi được bảo vệ cảnh quan tốt nhất — nên mẫu dữ liệu \\textbf{không đảm bảo tính đại diện} cho cả dòng sông dài $%s\\text{ km}$, bỏ qua các khu vực có nguy cơ xả thải cao như khu công nghiệp và khu dân cư đông đúc.\\\\
- \\textit{Đề xuất:} Cần chia chiều dài $%s\\text{ km}$ của con sông thành nhiều đoạn đều nhau và lấy mẫu nước tại tất cả các khu vực đặc trưng (thượng nguồn, đoạn qua khu công nghiệp, đoạn qua khu dân cư và hạ nguồn) vào cùng một thời điểm để có kết luận chính xác.
\\end{enumEX}'''
            % (chieu_dai, chieu_dai)
        )

    content = (
        '\\begin{minipage}{\\textwidth}\n'
        '\\begin{ex}\n'
        + str(noidungcauhoi) + '\n'
        '\\loigiai{\n' + str(loigiai) + '\n}\n'
        '\\end{ex}\n'
        '\\end{minipage}\n\n'
    )
    return content
