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
def bt_dang18_p3_b1_c5_ds7(self):
    # Dạng 18: Ứng dụng thống kê nông nghiệp ước lượng sản lượng qua mẫu ô ruộng
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        dien_tich_ha_10 = randint(35, 65)
        dien_tich_ha_str = str(Decimal(dien_tich_ha_10) / Decimal(10)).replace('.', ',')
        dien_tich_m2 = dien_tich_ha_10 * 1000
        so_o = 10
        dt_moi_o = 2
        tong_dt_mau = so_o * dt_moi_o
        nang_suat_100 = randint(62, 78)
        thoc_mau_dec = Decimal(nang_suat_100 * tong_dt_mau) / Decimal(100)
        thoc_mau_str = str(thoc_mau_dec).replace('.', ',')
        nang_suat_str = str(Decimal(nang_suat_100) / Decimal(100)).replace('.', ',')

        san_luong_kg = dien_tich_m2 * nang_suat_100 // 100
        san_luong_tan_dec = (Decimal(san_luong_kg) / Decimal(1000)).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)
        kq_str = str(san_luong_tan_dec).replace('.', ',')

        noidungcauhoi = (
            '''Một cánh đồng lúa có diện tích $%s\\text{ ha}$ ($1\\text{ ha} = 10\\,000\\text{ m}^2$). Để ước tính năng suất thu hoạch, kỹ sư nông nghiệp chọn ngẫu nhiên $%s$ ô ruộng tiêu biểu ở các vị trí khác nhau trên cánh đồng, mỗi ô có diện tích $%s\\text{ m}^2$. Tổng khối lượng thóc tươi thu hoạch được từ $%s$ ô mẫu là $%s\\text{ kg}$. Hỏi dựa trên mẫu đại diện này, sản lượng thóc tươi ước tính của cả cánh đồng là bao nhiêu tấn (làm tròn kết quả đến hàng phần mười)?'''
            % (dien_tich_ha_str, so_o, dt_moi_o, so_o, thoc_mau_str)
        )

        loigiai = (
            '''Đổi diện tích cánh đồng: $%s\\text{ ha} = %s\\text{ m}^2$.\\\\
Tổng diện tích của $%s$ ô ruộng mẫu là: $%s \\cdot %s = %s\\text{ m}^2$.\\\\
Năng suất thóc tươi trung bình trên $1\\text{ m}^2$ của mẫu đại diện là:\\\\
$%s : %s = %s\\text{ (kg/m}^2\\text{)}$.\\\\
Sản lượng thóc tươi ước tính của cả cánh đồng là:\\\\
$%s \\cdot %s = %s\\text{ kg} = %s\\text{ tấn}$.'''
            % (dien_tich_ha_str, dien_tich_m2, so_o, so_o, dt_moi_o, tong_dt_mau, thoc_mau_str, tong_dt_mau, nang_suat_str, dien_tich_m2, nang_suat_str, san_luong_kg, kq_str)
        )

        dapan = '\\shortans[0]{$%s$}\n' % (kq_str)

    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' +
        str(noidungcauhoi) + str(dapan) +
        '\\loigiai{ \n' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
